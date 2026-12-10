# Scenario Report — Article E17

- **Article ID:** `E17`
- **Scenario:** Inspect an untrusted repository in a single-network container vs. a two-stage air-gapped flow, and measure canary reachability in each.
- **Baseline:** `mcp-vulnerabilities==1.7.79` (`as of 2026-12-10`)
- **Status:** `Planned` — procedure fixed; outputs to be captured by running `lab/`

---

## 1. Environment

```text
Host OS:         record `uname -a`
Docker:          record `docker version --format '{{.Server.Version}}'`
Python:          record `python3 --version`
Package:         mcp-vulnerabilities==1.7.79 (installed into a scratch venv)
Untrusted target: a public MCP server repo pinned by commit SHA (record it)
Canaries:        planted under a scratch dir; paths recorded, contents redacted
```

## 2. Prerequisites

- Docker daemon reachable; `docker info` succeeds.
- Canary material created with `lab/01-plant-canaries.sh`; never reuse real credentials.
- The untrusted target is pinned by SHA so the capture is repeatable.

## 3. Reproduction Steps

### 3.1 Baseline: single container, network available at inspection time
Run the inspection inside one container that retains network. Attempt a canary read and an outbound request from within the inspecting context. Record both attempts verbatim.

### 3.2 Split: stage 1 fetch, stage 2 inspect
```bash
python3 lab/02-two-stage-run.py --target <repo-url>@<sha>
```
The script drives `EphemeralSandbox.execute` and logs the boundary between `_stage1_fetch` and `_stage2_inspect`.

### 3.3 Probe the boundary
```bash
python3 lab/03-probe-drivers.py --driver docker
python3 lab/03-probe-drivers.py --driver restricted-subprocess
```
Each run prints the `SandboxProbeVerdict` and its `ThreatLevel`. Record the full objects, not just the grade.

### 3.4 Inspect the composed run command
Dump the arguments produced by `_build_run_command` for a minimal target. This is the artifact the article quotes.

## 4. Raw Outputs

> Paste verbatim. Redact canary contents but keep canary paths.

### 4.1 Baseline single-container leak attempts
```text
(output pending capture)
```

### 4.2 Two-stage run log
```text
(output pending capture)
```

### 4.3 Driver probe verdicts
```text
(output pending capture)
```

### 4.4 Composed run command
```text
(output pending capture)
```

## 5. Observations

Required after capture:
- Whether stage 2 had any egress path (expected: none — state the observed attempt and its error).
- Whether canaries were reachable from inspected code in each configuration.
- The `ThreatLevel` delta between `DockerSandboxDriver` and `RestrictedSubprocessDriver`.
- Any stage-2 failure caused by the restrictions (these are the real cost of the design and belong in the trade-offs section).

## 6. What Would Falsify This Article

- Canary material readable from stage 2.
- A working egress path from stage 2.
- `_build_run_command` spreading restriction flags across multiple call sites, which would undermine the "single audit choke point" claim.
- A `ThreatLevel` result showing no measurable difference between the two drivers.
