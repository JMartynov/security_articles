# Technical Background — Article E17

- **Article ID:** `E17`
- **Baseline:** `mcp-vulnerabilities==1.7.79` (`as of 2026-12-10`)
- **Rule:** every claim is anchored to a path + symbol below. Docker flag specifics must be read from source at drafting time, not recalled.

---

## 1. Verified Source Anchors

| Repo | Version | Path | Symbols | Role in the article |
|:---|:---|:---|:---|:---|
| `JMartynov/mcp-vulnerabilities` | `1.7.79` | `src/mcp_vulnerabilities/sandbox/runner.py` | `EphemeralSandbox._build_run_command`, `._stage1_fetch`, `._get_installed_binary`, `._stage2_inspect`, `.execute` | The two-stage split and the single audit point for the run command |
| `JMartynov/mcp-vulnerabilities` | `1.7.79` | `src/mcp_vulnerabilities/probe/sandbox_prober.py` | `ThreatLevel`, `CanaryTokens`, `SandboxProbeVerdict`, `CanarySecretGuard`, `DockerSandboxDriver`, `RestrictedSubprocessDriver`, `SandboxProber` | Measurement: how leaky is the boundary, expressed as a verdict rather than an assumption |

## 2. The Stage Boundary

`EphemeralSandbox.execute` is the orchestrator. The article's structure mirrors the code:

1. **`_get_installed_binary`** — resolve the inspector binary deterministically before any untrusted code runs. Deterministic resolution matters because "whatever was on `PATH`" is itself attacker-influenceable in an untrusted repo.
2. **`_stage1_fetch`** — the only phase expected to require network. Its output is materialized content, not executed code.
3. **`_stage2_inspect`** — the phase that touches untrusted content. Network is not part of this phase's premise.
4. **`_build_run_command`** — composes the container invocation. This is the choke point: capability drops, network mode, mounts, and read-only settings are expressed here and nowhere else, which is what makes the design auditable.
5. **`execute`** — sequences stages 1→2 and owns cleanup (ephemerality).

## 3. The Measurement Layer

`SandboxProber` turns "we think the boundary holds" into a testable statement:

- `CanaryTokens` — planted artifacts that should be unreachable from the inspected code.
- `CanarySecretGuard` — guards the canary material so probing does not itself leak it.
- `SandboxProbeVerdict` — the structured outcome, carrying a `ThreatLevel`.
- `ThreatLevel` — the grading scale for how exposed the driver is.
- `DockerSandboxDriver` — the container-backed driver.
- `RestrictedSubprocessDriver` — the lighter-weight driver, whose weaker isolation must be stated plainly rather than implied.

## 4. Metrics To Capture (do not publish until measured)

| Metric | How to obtain | Status |
|:---|:---|:---|
| Effective capabilities inside stage 2 | `docker run … capsh --print` under the same flags | `pending capture` |
| Network reachability from stage 2 | `curl`/`getent` attempt inside stage 2, expected failure | `pending capture` |
| Canary reachability from inspected code | `SandboxProber` run with `CanaryTokens` planted | `pending capture` |
| `ThreatLevel` per driver | Same probe matrix, `DockerSandboxDriver` vs `RestrictedSubprocessDriver` | `pending capture` |
| Stage 1 vs stage 2 wall-clock split | Timestamped logs from `execute` | `pending capture` |

## 5. Explicitly Not Claimed
- That `DockerSandboxDriver` is a hardened runtime for hostile code beyond the probe's threat model.
- That `RestrictedSubprocessDriver` provides container-grade isolation.
- Any `ThreatLevel` value before it is produced by an actual probe run recorded in `lab/`.

## 6. Re-Verification Checklist (before drafting)
1. `git -C mcp-vulnerabilities show v1.7.79:src/mcp_vulnerabilities/sandbox/runner.py`
2. `git -C mcp-vulnerabilities show v1.7.79:src/mcp_vulnerabilities/probe/sandbox_prober.py`
3. Record the literal flag set composed by `_build_run_command` — the article must quote it, not paraphrase it.
4. Confirm `ThreatLevel` member names so prose uses the real vocabulary.
