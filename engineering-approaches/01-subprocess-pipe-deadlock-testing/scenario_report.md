# Scenario Report — Article #E01

**Status:** `Planned` — metrics below are targets to be captured by the lab scripts, not measured results.
**Qualifier:** All numbers are marked *planned* and must be replaced with observed outputs before publication.

---

## 1. Environment

| Component | Value |
|:---|:---|
| OS | macOS 15 (arm64) and Ubuntu 24.04 (x86_64) CI runner |
| Python | 3.12 |
| Test runner | `pytest` with `pytest-timeout` |
| Repo under test | `JMartynov/mcp-vulnerabilities` @ `as of 2026-12-10` |
| Transport module | `src/mcp_vulnerabilities/probe/transport.py` |
| Acceptance test | `tests/test_acceptance_transport_deadlock.py` |

## 2. Reproduction Commands

```bash
# Fast deterministic tier
pytest tests/test_acceptance_transport_deadlock.py -k MOCK_STDIO_DEADLOCK_CODE -v

# Live unmocked tier
pytest tests/test_acceptance_transport_deadlock.py -k test_live_stdio_unmocked_stderr_flood_deadlock -v --timeout=30
```

## 3. Planned Measurements

| Metric | Target | How Measured |
|:---|:---|:---|
| Mocked-case runtime | *planned* sub-second | `pytest --durations=0` |
| Live-case runtime | *planned* under the timeout | `pytest --durations=0` |
| Stderr bytes flooded | *planned* multi-megabyte blob | Child writes a fixed-size blob in a loop |
| Frames received | *planned* one sentinel-framed response | Assertion in the live test |
| Timeout before fix | *planned* hang until harness kill | Run the same test against a single-threaded reader |

## 4. Raw Output Placeholder

Capture the `pytest -v` transcript into `lab/observed_outputs.md` after the scripts run. Do **not** paste invented timings into the article.

## 5. Control Experiment

Run the live test against a deliberately single-threaded reader (stderr not drained) to show the hang, then against `StdioTransport` to show the pass. The diff between the two runs is the article's proof.
