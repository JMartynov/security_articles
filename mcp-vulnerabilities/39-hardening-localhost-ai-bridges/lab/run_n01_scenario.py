"""Article N01 live verification scenario using labrunner (zero-mount Lima VM)."""

from __future__ import annotations

import asyncio
import json
from pathlib import Path
from typing import Any

from labrunner.driver import Sandbox
from labrunner.models import LimaSpec

HERE = Path(__file__).resolve().parent
IMG_DIR = HERE.parent / "img"
OUTPUT_JSON = HERE / "scenario_outputs.json"
PROBE_SCRIPT = HERE / "bridge_probe_lab.py"
STAGE_DIR = Path("/tmp/lab-n01-stage")
VENV = "/tmp/venv"
VULN = f"{VENV}/bin/mcp-vuln"
PY = f"{VENV}/bin/python"


async def _run(
    session: Any,
    records: list[dict[str, Any]],
    label: str,
    command: str,
    *,
    timeout: float = 180.0,
    check: bool = False,
) -> Any:
    result = await session.run(command, check=check, timeout=timeout)
    records.append(
        {
            "label": label,
            "command": command,
            "returncode": result.returncode,
            "stdout": result.stdout,
            "stderr": result.stderr,
        }
    )
    return result


async def main() -> None:
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    STAGE_DIR.mkdir(parents=True, exist_ok=True)

    spec = LimaSpec(
        name="lab-n01",
        arch="aarch64",
        vm_type="vz",
        mounts=[],
        ephemeral=True,
        stage_dir=STAGE_DIR,
    )

    commands: list[dict[str, Any]] = []
    screenshots: list[dict[str, str]] = []
    probe_json: Any = None
    uname_stdout = ""
    python_version_stdout = ""
    pypi_version = ""
    installed_source_info = ""

    async with Sandbox.open(spec) as session:
        # 1. Provision isolated Ubuntu VM
        await _run(
            session,
            commands,
            "apt-install-deps",
            "sudo DEBIAN_FRONTEND=noninteractive apt-get update && "
            "sudo DEBIAN_FRONTEND=noninteractive apt-get install -y python3-venv git curl",
            timeout=300,
            check=True,
        )
        await _run(
            session,
            commands,
            "create-venv",
            f"python3 -m venv {VENV} && {VENV}/bin/pip install --upgrade pip",
            timeout=300,
            check=True,
        )

        # 2. Check PyPI package vs main Wave 30-32 bridge gates
        await _run(
            session,
            commands,
            "pip-install-pypi",
            f"{VENV}/bin/pip install --no-input mcp-vulnerabilities",
            timeout=600,
            check=True,
        )
        pypi_check = await _run(
            session,
            commands,
            "check-pypi-gates",
            f'{PY} -c "import mcp_vulnerabilities, mcp_vulnerabilities.daemon.bridge as b; '
            "print(mcp_vulnerabilities.__version__, hasattr(b.BridgeDaemon, '_is_valid_host'), "
            "hasattr(b.BridgeDaemon, '_challenge_allowed'))\"",
            timeout=60,
        )
        pypi_version = pypi_check.stdout.strip()

        if "False" in pypi_version:
            await _run(
                session,
                commands,
                "pip-install-main",
                f"{VENV}/bin/pip install --no-input --force-reinstall "
                '"git+https://github.com/JMartynov/mcp-vulnerabilities.git@main"',
                timeout=600,
                check=True,
            )

        sha_res = await _run(
            session,
            commands,
            "installed-package-meta",
            f'{PY} -c "import importlib.metadata as m, json; '
            "dist = m.distribution('mcp-vulnerabilities'); "
            "print('version:', dist.version); "
            "durl = dist.read_text('direct_url.json'); "
            "print('direct_url:', durl.strip() if durl else 'PyPI')\"",
            timeout=60,
        )
        installed_source_info = sha_res.stdout.strip()

        # 3. Environment metadata
        uname_res = await _run(session, commands, "uname", "uname -a", timeout=60)
        uname_stdout = uname_res.stdout.strip()
        py_res = await _run(session, commands, "python-version", f"{PY} --version", timeout=60)
        python_version_stdout = py_res.stdout.strip()

        # 4. CLI checks
        await _run(session, commands, "vuln-version", f"{VULN} --version", timeout=60)
        await _run(session, commands, "bridge-help", f"{VULN} bridge --help", timeout=60)
        await _run(
            session,
            commands,
            "bridge-reject-0000",
            f"{VULN} bridge --host 0.0.0.0",
            timeout=60,
        )

        # 5. Stage and run lab/bridge_probe_lab.py inside zero-mount VM
        await session.artifacts.write_text(
            "/tmp/work/bridge_probe_lab.py",
            PROBE_SCRIPT.read_text(encoding="utf-8"),
        )
        probe_res = await _run(
            session,
            commands,
            "run-bridge-probe-lab",
            f"{PY} /tmp/work/bridge_probe_lab.py",
            timeout=120,
            check=True,
        )
        try:
            probe_json = json.loads(probe_res.stdout)
        except json.JSONDecodeError:
            probe_json = {"raw": probe_res.stdout}

        # 6. Live daemon HTTP/curl probes (default wildcard vs pinned origin)
        live_probe_cmd = r'''
set -eu
cat > /tmp/work/live_curl_demo.sh <<'SH'
#!/usr/bin/env bash
set -u
PY=/tmp/venv/bin/python

echo "$ mcp-vuln bridge --host 0.0.0.0"
/tmp/venv/bin/mcp-vuln bridge --host 0.0.0.0 2>&1 || echo "[exit code: $?]"
echo ""

echo "$ python -m mcp_vulnerabilities.daemon.bridge --port 18765 --allow-stdio-spawn &"
$PY -m mcp_vulnerabilities.daemon.bridge --port 18765 --allow-stdio-spawn >/tmp/b1.out 2>/tmp/b1.err &
PID1=$!
sleep 1.2
echo "$ curl -s -i http://127.0.0.1:18765/api/v1/auth/challenge | head -n 6"
curl -s -i http://127.0.0.1:18765/api/v1/auth/challenge | tr -d '\r' | head -n 6
echo ""
kill $PID1 2>/dev/null || true
wait $PID1 2>/dev/null || true

echo "$ python -m mcp_vulnerabilities.daemon.bridge --port 18766 --allow-stdio-spawn --allowed-origins https://app.example.com &"
$PY -m mcp_vulnerabilities.daemon.bridge --port 18766 --allow-stdio-spawn --allowed-origins https://app.example.com >/tmp/b2.out 2>/tmp/b2.err &
PID2=$!
sleep 1.2
echo "$ curl -s -o /dev/null -w 'prefix_spoof=%{http_code}\n' -H 'Origin: http://localhost:3000.evil.com' http://127.0.0.1:18766/health"
curl -s -o /dev/null -w "prefix_spoof=%{http_code}\n" -H "Origin: http://localhost:3000.evil.com" http://127.0.0.1:18766/health
echo "$ curl -s -o /dev/null -w 'dns_rebind=%{http_code}\n' -H 'Host: evil.com:18766' http://127.0.0.1:18766/health"
curl -s -o /dev/null -w "dns_rebind=%{http_code}\n" -H "Host: evil.com:18766" http://127.0.0.1:18766/health
echo "$ curl -s -o /dev/null -w 'pinned_origin_challenge=%{http_code}\n' -H 'Origin: https://app.example.com' http://127.0.0.1:18766/api/v1/auth/challenge"
curl -s -o /dev/null -w "pinned_origin_challenge=%{http_code}\n" -H "Origin: https://app.example.com" http://127.0.0.1:18766/api/v1/auth/challenge
kill $PID2 2>/dev/null || true
wait $PID2 2>/dev/null || true
SH
chmod +x /tmp/work/live_curl_demo.sh
bash /tmp/work/live_curl_demo.sh
'''
        await _run(session, commands, "live-curl-probes", live_probe_cmd, timeout=120, check=True)

        # 7. Capture terminal SVG/PNG screenshots (with explicit $ command lines visible)
        async def _capture(
            command_text: str,
            stem: str,
            *,
            cols: int = 112,
            rows: int = 28,
            wait_pattern: str | None = None,
        ) -> None:
            pty = await session.open_pty(command_text, cols=cols, rows=rows)
            try:
                if wait_pattern is not None:
                    await pty.wait_for(wait_pattern, timeout=60.0)
                await pty.read_until_idle(idle_ms=800, max_wait=8.0)
                svg_path, png_path = pty.capture.save_svg_and_png(IMG_DIR / stem)
            finally:
                await pty.close()
            screenshots.append(
                {
                    "command": command_text,
                    "svg": str(svg_path),
                    "png": str(png_path),
                }
            )

        await _capture(
            "bash /tmp/work/live_curl_demo.sh",
            "bridge-cli-guardrails",
            cols=134,
            rows=23,
            wait_pattern=r"pinned_origin_challenge=200",
        )

        probe_view_cmd = (
            "printf '$ /tmp/venv/bin/python /tmp/work/bridge_probe_lab.py\\n'; "
            f"{PY} /tmp/work/bridge_probe_lab.py | {PY} -c "
            "\"import sys, json; d = json.load(sys.stdin); "
            "print('naive_bridge :', d['naive_bridge_cross_origin_and_rebound']['status'], "
            "'ACAO=' + str(d['naive_bridge_cross_origin_and_rebound']['acao'])); "
            "print('gate1_bind   :', d['gate1_non_loopback_bind']); "
            "print('gate2_origin :', {k: v['status'] for k, v in d['gate2_origin_probes'].items()}); "
            "print('gate3_host   :', {k: v['status'] for k, v in d['gate3_host_probes'].items()}); "
            "g4 = d['gate4_and_5a_auth_and_stdio_default']; "
            "print('gate4_auth   : missing_token=' + str(g4['missing_token_status']), "
            "'stdio_disabled=' + str(g4['valid_token_stdio_disabled_status'])); "
            "print('cli_origins  :', d['cli_resolve_bridge_origins']); "
            "print('gate5b_wild  : challenge=' + str(d['gate5b_challenge_suppressed_with_wildcard']['status'])); "
            "print('gate5c_pinned:', d['gate5c_pinned_origin_stdio_session'])\""
        )
        await _capture(
            probe_view_cmd,
            "bridge-probe-lab",
            cols=124,
            rows=14,
            wait_pattern=r"gate5c_pinned:",
        )

    payload: dict[str, Any] = {
        "scenario": "n01-hardening-localhost-ai-bridges",
        "spec": {
            "name": spec.name,
            "arch": spec.arch,
            "vm_type": spec.vm_type,
            "ephemeral": spec.ephemeral,
            "mounts": spec.mounts,
        },
        "environment": {
            "uname": uname_stdout,
            "python_version": python_version_stdout,
            "pypi_check": pypi_version,
            "installed_source_info": installed_source_info,
        },
        "commands": commands,
        "probe_json": probe_json,
        "screenshots": screenshots,
    }
    OUTPUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Scenario complete:", OUTPUT_JSON)
    for shot in screenshots:
        print("Screenshot:", shot["png"])


if __name__ == "__main__":
    asyncio.run(main())
