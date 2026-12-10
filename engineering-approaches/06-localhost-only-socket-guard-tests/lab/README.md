# Lab — Article #E06

Reproduction harness for *Stopping Accidental Network Calls in Unit Tests with a Localhost-Only Socket Guard*.

**Status:** `Planned` — no script committed yet. `observed_outputs.md` is expected but not yet populated.

---

## 1. Prerequisites

- Python 3.12+ in a clean virtualenv.
- `pytest` installed.
- A read-only clone of `JMartynov/mcp-fingerprints` pinned to a commit SHA.
- No outbound network required by the demonstration itself — all "blocked" probes target RFC 5737 documentation addresses.

---

## 2. Reproduction Commands

```bash
cd engineering-approaches/06-localhost-only-socket-guard-tests/lab
git clone https://github.com/JMartynov/mcp-fingerprints work/mcp-fingerprints
cd work/mcp-fingerprints && git rev-parse HEAD
```

Record the SHA. Then from the lab directory:

```bash
python -m venv .venv && . .venv/bin/activate
pip install -e work/mcp-fingerprints pytest
python ../run_guard_probes.py --repo work/mcp-fingerprints
```

**[PLANNED — `run_guard_probes.py` does not exist yet. The script plan below defines it.]**

---

## 3. Script Plan

### `run_guard_probes.py`

1. **Preflight** — print `git rev-parse HEAD` and `git status --porcelain` for the pinned clone.
2. **Read the guard** — parse and print verbatim the four anchors from `tests/conftest.py`: `ALLOWED_HOSTS`, `_blocked_connect`, `network_guard`, `pytest_configure`. Failing to find any of them should abort the run with a clear message, because the article cannot describe what it did not read.
3. **Probe suite** — write a temporary `test_probe_guard.py` into `/tmp` (never into the clone) containing four tests:
   - `test_guard_blocks_reserved_address` — `connect(("192.0.2.1", 443))` must raise.
   - `test_guard_allows_loopback` — connect to a locally-bound listener on `127.0.0.1` must succeed.
   - `test_guard_catches_urllib` — `urllib.request.urlopen("http://192.0.2.1/")` must fail *from the guard*, not from DNS or timeout.
   - `test_guard_respects_opt_out_marker` — a test carrying the registered marker must bypass the guard.
4. **Run** — `pytest /tmp/test_probe_guard.py -v --rootdir=<clone>` so that the clone's `conftest.py` is picked up. Capture stdout.
5. **Overhead measurement** — run the clone's real suite with `pytest --durations=0` twice: once normally, once with the opt-out marker applied across the module(s) that the guard covers. Record both wall-clock totals and the delta.
6. **Postflight** — confirm the clone's `git status --porcelain` is empty (the probe file was written to `/tmp`, not the clone).

### `capture_env.py`

Prints OS, CPU, RAM, Python version, pytest version. Written verbatim into `observed_outputs.md`.

### `observed_outputs.md`

Not yet written. When populated it must contain, in order:

- Environment block from `capture_env.py`.
- Pinned commit SHA.
- The four verbatim anchors from `tests/conftest.py`.
- Probe results (four lines: block-reserved, allow-loopback, catch-urllib, honour-marker).
- The exact failure message raised by the guard for the `192.0.2.1` probe.
- Both `--durations=0` summaries and the delta.
- Final `git status --porcelain` (must be empty).

---

## 4. Non-Goals

- The harness must **not** write into the pinned clone; probe files go to `/tmp`.
- The harness must **not** contact any real external host. Every "blocked" target is in RFC 5737 space.
- The harness must **not** attempt to defeat the guard — the point is to demonstrate it, not to find bypasses for publication (bypass analysis is out of scope for this article).
