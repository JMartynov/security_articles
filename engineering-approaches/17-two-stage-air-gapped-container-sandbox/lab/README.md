# Lab — Article E17: Two-Stage Air-Gapped Container Sandbox

Reproduction for the fetch/inspect split and for measuring how leaky each driver actually is.

- **Baseline:** `mcp-vulnerabilities==1.7.79` (`as of 2026-12-10`)
- **Safety:** all canary material is synthetic and planted under `lab/canaries/`; nothing here touches real credentials.

---

## Scripts

### `01-plant-canaries.sh`
Creates synthetic canary files (fake token shapes, fake `~/.aws/credentials`, fake `~/.ssh/id_ed25519`) under `lab/canaries/` and prints their absolute paths. Idempotent; regenerates deterministically.

### `02-two-stage-run.py`
Drives `EphemeralSandbox.execute` against a pinned target.
- Args: `--target <repo-url>@<sha>`, `--keep-workdir` (inspection only).
- Logs the exact boundary between `_stage1_fetch` and `_stage2_inspect` with timestamps.
- Fails closed if `_get_installed_binary` cannot resolve the inspector binary.

### `03-probe-drivers.py`
Runs `SandboxProber` with `CanaryTokens` planted, against `DockerSandboxDriver` and `RestrictedSubprocessDriver`.
- Prints the full `SandboxProbeVerdict` (JSON), including `ThreatLevel`.
- Uses `CanarySecretGuard` so probe failures do not print the canary contents.

### `04-dump-run-command.py`
Prints the argument vector produced by `_build_run_command`, one token per line, so the article can quote flags exactly.

### `05-baseline-single-container.sh`
The deliberately weaker configuration: one container that keeps network during inspection. Exists only to produce the "before" capture in `scenario_report.md` §4.1.

## Conventions

- Target commits are pinned; unpinned runs are considered invalid evidence.
- Outputs land in `lab/out/` and are pasted unedited into `scenario_report.md`.
- Any run that cannot demonstrate the stage boundary is recorded as a failure, not retried until it looks right.
