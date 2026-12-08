"""Article #01 live verification scenario using labrunner."""

from __future__ import annotations

import asyncio
import json
from pathlib import Path
from typing import Any

from labrunner.driver import Sandbox
from labrunner.models import LimaSpec

IMG_DIR = Path(__file__).resolve().parent.parent / "img"
OUTPUT_JSON = Path(__file__).resolve().parent / "scenario_outputs.json"
STAGE_DIR = Path(__file__).resolve().parent / "artifacts"
VENV = "/tmp/mcp_venv"

FINGERPRINTS = f"{VENV}/bin/mcp-fingerprints"
VULN = f"{VENV}/bin/mcp-vuln"

CONFIG_SCRIPT = r'''
import json
from pathlib import Path

home = Path.home()


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


write_json(
    home / ".cursor" / "mcp.json",
    {
        "mcpServers": {
            "filesystem": {
                "command": "npx",
                "args": [
                    "-y",
                    "@modelcontextprotocol/server-filesystem@0.6.2",
                    "/tmp",
                ],
            },
            "github": {
                "command": "npx",
                "args": [
                    "-y",
                    "@modelcontextprotocol/server-github@2025.4.8",
                ],
                "env": {
                    "GITHUB_PERSONAL_ACCESS_TOKEN": (
                        "ghp_EXAMPLE000000000000000000000000000"
                    )
                },
            },
        }
    },
)

write_json(
    home / ".config" / "Claude" / "claude_desktop_config.json",
    {
        "mcpServers": {
            "fetch": {
                "command": "uvx",
                "args": ["mcp-server-fetch@2025.1.17"],
            }
        }
    },
)

write_json(
    home / ".claude.json",
    {
        "mcpServers": {
            "aws-docs": {
                "command": "npx",
                "args": ["-y", "@aws/mcp-server-example@1.0.0"],
                "env": {"AWS_ACCESS_KEY_ID": "AKIAEXAMPLE0000000000"},
            }
        },
        "projects": {
            "/tmp/demo-repo": {
                "mcpServers": {
                    "git": {
                        "command": "uvx",
                        "args": ["mcp-server-git@2025.1.14"],
                    }
                }
            }
        },
    },
)

write_json(
    home / ".codeium" / "windsurf" / "mcp_config.json",
    {
        "mcpServers": {
            "postgres": {
                "command": "npx",
                "args": [
                    "-y",
                    "@modelcontextprotocol/server-postgres@0.6.2",
                ],
                "env": {
                    "POSTGRES_URL": (
                        "postgresql://demo:EXAMPLEPASS@localhost:5432/app"
                    )
                },
            }
        }
    },
)

write_json(
    home / ".config" / "zed" / "settings.json",
    {
        "context_servers": {
            "sqlite-mcp": {
                "command": {
                    "path": "uvx",
                    "args": [
                        "mcp-server-sqlite",
                        "--db-path",
                        "/tmp/demo.db",
                    ],
                    "env": {},
                }
            }
        }
    },
)

write_json(
    home / ".mycorp-ai" / "mcp.json",
    {
        "mcpServers": {
            "corp-jira": {
                "command": "npx",
                "args": ["-y", "@mycorp/jira-mcp@1.2.0"],
                "env": {"JIRA_API_TOKEN": "JIRA_TOKEN_EXAMPLE_0000"},
            }
        }
    },
)

(home / ".mcp_fingerprints.toml").write_text(
    "[mcp_fingerprints]\n"
    'clients = ["Claude", "Cursor", "Zed"]\n'
    "semantic_search = false\n"
    'default_dir = "data/fingerprints"\n'
    "concurrency = 8\n",
    encoding="utf-8",
)

write_json(
    Path("/tmp/custom_clients.json"),
    {"mycorp-ai": {"paths": ["~/.mycorp-ai/mcp.json"]}},
)
'''


async def _run(
    session: Any,
    records: list[dict[str, Any]],
    label: str,
    command: str,
    *,
    timeout: float = 120.0,
    check: bool = False,
) -> Any:
    """Run ``command`` in the sandbox and record its full result."""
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
        name="art01-shadow-mcp",
        arch="aarch64",
        vm_type="vz",
        mounts=[],
        ephemeral=True,
        stage_dir=STAGE_DIR,
    )

    commands: list[dict[str, Any]] = []
    screenshots: list[dict[str, str]] = []
    baseline: Any = None
    pip_show_stdout = ""
    uname_stdout = ""
    python_version_stdout = ""

    async with Sandbox.open(spec) as session:
        # Provision the zero-mount VM.
        await _run(
            session,
            commands,
            "apt-install-python3-venv",
            "sudo DEBIAN_FRONTEND=noninteractive apt-get update && "
            "sudo DEBIAN_FRONTEND=noninteractive apt-get install -y python3-venv",
            timeout=300,
            check=True,
        )
        await _run(
            session,
            commands,
            "create-venv-and-upgrade-pip",
            f"python3 -m venv {VENV} && {VENV}/bin/pip install --upgrade pip",
            timeout=600,
            check=True,
        )
        await _run(
            session,
            commands,
            "pip-install-mcp-packages",
            f"{VENV}/bin/pip install --no-input mcp-fingerprints mcp-vulnerabilities",
            timeout=1200,
            check=True,
        )
        pip_show_result = await _run(
            session,
            commands,
            "pip-show",
            f"{VENV}/bin/pip show mcp-fingerprints mcp-vulnerabilities",
            timeout=120,
            check=True,
        )
        pip_show_stdout = pip_show_result.stdout

        # Populate mock AI client configs (fake credentials only).
        config_command = (
            "python3 - <<'PY'\n" + CONFIG_SCRIPT.strip("\n") + "\nPY\n"
        )
        await _run(
            session,
            commands,
            "write-mock-mcp-configs",
            config_command,
            timeout=120,
            check=True,
        )

        # Capture CLI behaviour.
        await _run(
            session,
            commands,
            "fingerprints-version",
            f"{FINGERPRINTS} --version",
            timeout=120,
        )
        await _run(
            session,
            commands,
            "fingerprints-scan-global",
            f"{FINGERPRINTS} scan-configs --no-probe-live --scan-global",
            timeout=300,
        )
        await _run(
            session,
            commands,
            "fingerprints-save-baseline",
            f"{FINGERPRINTS} scan-configs --no-probe-live "
            "--save-baseline /tmp/baseline.json",
            timeout=300,
        )
        baseline_result = await _run(
            session,
            commands,
            "read-baseline",
            "cat /tmp/baseline.json",
            timeout=120,
        )
        try:
            baseline = json.loads(baseline_result.stdout)
        except json.JSONDecodeError:
            baseline = {"raw": baseline_result.stdout}
        await _run(
            session,
            commands,
            "fingerprints-custom-clients",
            f"{FINGERPRINTS} scan-configs --no-probe-live "
            "--custom-clients /tmp/custom_clients.json",
            timeout=300,
        )
        await _run(
            session,
            commands,
            "fingerprints-scan-global-from-tmp",
            f"cd /tmp && {FINGERPRINTS} scan-configs --no-probe-live "
            "--scan-global",
            timeout=300,
        )
        await _run(
            session,
            commands,
            "fingerprints-scan-mycorp-path",
            f"{FINGERPRINTS} scan-configs --no-probe-live "
            "--path ~/.mycorp-ai/mcp.json",
            timeout=300,
        )
        await _run(
            session,
            commands,
            "vuln-version",
            f"{VULN} --version",
            timeout=120,
        )
        await _run(
            session,
            commands,
            "vuln-audit-no-db",
            f"{VULN} audit --all-clients",
            timeout=600,
        )
        await _run(
            session,
            commands,
            "fetch-vuln-db",
            "curl -fsSL -o ~/vulnerabilities.json.gz "
            "https://raw.githubusercontent.com/JMartynov/mcp-vulnerabilities/"
            "main/vulnerabilities.json.gz",
            timeout=300,
            check=True,
        )
        await _run(
            session,
            commands,
            "vuln-audit-all-clients",
            f"{VULN} audit --all-clients",
            timeout=600,
        )

        # Environment metadata.
        uname_result = await _run(
            session,
            commands,
            "uname",
            "uname -a",
            timeout=60,
        )
        uname_stdout = uname_result.stdout
        python_version_result = await _run(
            session,
            commands,
            "python-version",
            "python3 --version",
            timeout=60,
        )
        python_version_stdout = python_version_result.stdout

        # Terminal screenshots (capped at MAX_SCREENSHOT_ROWS to avoid oversized captures).
        MAX_SCREENSHOT_ROWS = 32

        async def _capture(
            command_text: str,
            stem: str,
            *,
            cols: int = 115,
            rows: int = 32,
            wait_pattern: str | None = None,
        ) -> None:
            bounded_rows = min(rows, MAX_SCREENSHOT_ROWS)
            pty = await session.open_pty(
                command_text, cols=cols, rows=bounded_rows
            )
            try:
                if wait_pattern is not None:
                    await pty.wait_for(wait_pattern, timeout=90.0)
                await pty.read_until_idle(idle_ms=800, max_wait=10.0)
                svg_path, png_path = pty.capture.save_svg_and_png(
                    IMG_DIR / stem
                )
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
            f"cd /tmp && {FINGERPRINTS} scan-configs --no-probe-live "
            "--scan-global",
            "scan-configs",
            cols=115,
            rows=14,
            wait_pattern=r"sqlite-mcp",
        )
        await _capture(
            f"(NO_COLOR=1 {VULN} audit --all-clients 2>&1 || true) | "
            "sed -n '1,22p; /^SUMMARY:/,$p' | "
            "python3 -c 'import sys; sys.stdout.write("
            "sys.stdin.read().replace(\"\\ufe0f\", \"\"))'",
            "mcp-vuln-audit",
            cols=115,
            rows=30,
            wait_pattern=r"SUMMARY:",
        )

    payload: dict[str, Any] = {
        "scenario": "art01-shadow-mcp",
        "spec": {
            "name": spec.name,
            "arch": spec.arch,
            "vm_type": spec.vm_type,
            "ephemeral": spec.ephemeral,
            "mounts": spec.mounts,
            "stage_dir": str(spec.stage_dir),
        },
        "venv": VENV,
        "environment": {
            "uname": uname_stdout.strip(),
            "python_version": python_version_stdout.strip(),
            "pip_show": pip_show_stdout,
        },
        "commands": commands,
        "baseline": baseline,
        "screenshots": screenshots,
    }

    OUTPUT_JSON.write_text(
        json.dumps(payload, indent=2) + "\n", encoding="utf-8"
    )

    print("Article #01 scenario completed")
    print(f"Commands captured: {len(commands)}")
    print(f"Screenshots: {len(screenshots)}")
    for shot in screenshots:
        print(f"  SVG: {shot['svg']}")
        print(f"  PNG: {shot['png']}")
    print(f"Results written to: {OUTPUT_JSON}")


if __name__ == "__main__":
    asyncio.run(main())
