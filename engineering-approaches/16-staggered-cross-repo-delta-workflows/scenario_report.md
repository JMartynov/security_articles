# Scenario Report — Article E16

- **Article ID:** `E16`
- **Scenario:** Two repos, two crons, one hand-off event — measuring whether the delta gate suppresses no-op releases and whether the event path removes the overlap window.
- **Baseline:** `mcp-fingerprints==1.4.34`, `mcp-vulnerabilities==1.7.79` (`as of 2026-12-10`)
- **Status:** `Planned` — reproduction procedure fixed; outputs to be captured by running `lab/`

---

## 1. Environment

```text
OS:              macOS / Linux (record exact `uname -a`)
Python:          record `python3 --version`
Tooling:         gh (authenticated), jq, yq, git
Repos cloned:    mcp-fingerprints @ v1.4.34
                 mcp-vulnerabilities @ v1.7.79
Network:         required only for `gh` API calls; delta-gate test runs offline
```

## 2. Prerequisites

- `gh auth status` succeeds and the token can read Actions runs for both repos.
- Both repos are cloned at the tags above; no local modifications (`git status --porcelain` empty).
- A scratch directory for captured JSON exists and is git-ignored.

## 3. Reproduction Steps

### 3.1 Inventory the triggers (static, no network writes)
```bash
cd mcp-fingerprints && yq '.on' .github/workflows/daily_sync.yml
cd ../mcp-vulnerabilities && yq '.on' .github/workflows/cross_repo_sync.yml
cd ../mcp-vulnerabilities && yq '.on' .github/workflows/daily_sync.yml
```
Capture the full YAML, not a paraphrase. The stagger argument depends on the literal cron strings.

### 3.2 Observe the event path exists
```bash
grep -n "upstream_fingerprints_updated" -r .github/workflows/
```
Expected: at least one listener on `repository_dispatch` with that type, and (separately) a publisher in the upstream repo.

### 3.3 Exercise the delta gate locally
```bash
python3 lab/03-verify-delta-gate.py
```
Script contract: build two payloads that differ *only* in ordering/timestamps, and two that differ in an affected range or a severity; print the four digests and the `evaluate_deltas` verdicts.

### 3.4 Compare cron latency vs. event latency (historical)
```bash
gh run list -R JMartynov/mcp-vulnerabilities --event repository_dispatch --limit 20 --json createdAt,updatedAt,conclusion
gh run list -R JMartynov/mcp-vulnerabilities --event schedule --limit 20 --json createdAt,updatedAt,conclusion
```
Record raw JSON. Derive latency only from these two datasets, never from memory.

## 4. Raw Outputs

> Paste verbatim. Do not summarize, reorder, or round. Each block is filled in by the step that produces it.

### 4.1 Trigger inventory (step 3.1)
```text
(output pending capture)
```

### 4.2 Event-path grep (step 3.2)
```text
(output pending capture)
```

### 4.3 Delta gate verdicts (step 3.3)
```text
(output pending capture)
```

### 4.4 Historical run comparison (step 3.4)
```text
(output pending capture)
```

## 5. Observations

Fill only after §4 is complete. Minimum required statements:
- Whether a timestamp-only change produced an identical delta digest (this is the article's central claim).
- Whether the event-triggered runs and schedule-triggered runs differ in observed latency, and by how much in the captured sample.
- Any counter-example found: a substantive change that the gate suppressed.

## 6. What Would Falsify This Article

- Timestamp-only payload changes moving the delta digest.
- A substantive severity change that `evaluate_deltas` reports as no-op.
- Evidence that the `repository_dispatch` path is not actually emitted by the upstream workflow at `v1.4.34`.

If any of these reproduce, the article's framing must change before drafting.
