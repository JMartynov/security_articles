# Scenario Report — Article #E06

**Scenario name:** `localhost-only-socket-guard`
**Status:** `Planned` — outline only; no metrics captured yet.
**Target repo:** `JMartynov/mcp-fingerprints`
**Environment:** macOS `arm64`, Python 3.12+, `pytest`, network available but not required by the demonstration.

---

## 1. Reproducible Lab Outline

### Step 1 — Clone and pin

```bash
git clone https://github.com/JMartynov/mcp-fingerprints
cd mcp-fingerprints
git rev-parse HEAD > /tmp/e06_pinned_sha.txt
```

### Step 2 — Read the guard as written

Open `tests/conftest.py` and record verbatim:

- the contents of `ALLOWED_HOSTS`,
- the body of `_blocked_connect` including the exception class and message,
- the decorator/signature of `network_guard`,
- the marker registration in `pytest_configure`.

These four captures go into `observed_outputs.md` **before** anything is run, because otherwise the article risks describing the guard from memory.

### Step 3 — Confirm the guard is installed

Run the suite with a deliberately broken test that tries to connect to a documentation-reserved address:

```python
# throwaway probe — do not commit
import socket
def test_guard_fires():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        with pytest.raises(Exception):  # narrow to the real class after Step 2
            s.connect(("192.0.2.1", 443))
```

The address `192.0.2.1` is in TEST-NET-1 (RFC 5737) and is guaranteed not to be a real host. Confirm the guard raises.

### Step 4 — Confirm loopback is permitted

Start a trivial loopback TCP listener in the test process and confirm `connect(("127.0.0.1", <port>))` succeeds, proving the allowlist is not a blanket ban.

### Step 5 — Confirm the guard catches a higher-level client

Attempt an `urllib.request.urlopen("http://192.0.2.1/")` inside a test and confirm the failure surfaces from the guard (not from DNS or a connection timeout). This demonstrates the "any library" claim.

### Step 6 — Confirm the opt-out marker works

Mark a throwaway test with the registered marker and confirm it can reach the reserved address (or at least that the guard is bypassed for it). Document the marker's exact spelling.

### Step 7 — Measure suite overhead

Run `pytest --durations=0` on the real suite with the guard installed, and again with `network_guard` disabled via the opt-out marker on the whole module, and record the wall-clock delta.

---

## 2. Expected Metrics to Capture

| Metric | How to capture | Status |
|:---|:---|:---:|
| Literal contents of `ALLOWED_HOSTS` | verbatim read | `[PLANNED]` |
| Exception class raised by `_blocked_connect` | verbatim read + observed | `[PLANNED]` |
| Marker name registered in `pytest_configure` | verbatim read | `[PLANNED]` |
| Guard fires on non-loopback (TEST-NET-1) | probe test result | `[PLANNED]` |
| Guard permits loopback | probe test result | `[PLANNED]` |
| Guard catches `urllib` call | probe test result | `[PLANNED]` |
| Opt-out marker bypasses guard | probe test result | `[PLANNED]` |
| Full suite wall-clock with guard | `pytest --durations=0` | `[PLANNED]` |
| Full suite wall-clock without guard | `pytest --durations=0` | `[PLANNED]` |
| Delta | subtraction | `[PLANNED]` |
| Test count in the suite | `pytest --collect-only -q \| tail -1` | `[PLANNED]` |
| Machine spec | `uname -a`, CPU, RAM | `[PLANNED]` |

---

## 3. Raw Output Capture

`lab/observed_outputs.md` must contain, verbatim:

- Pinned commit SHA.
- The four verbatim reads from `tests/conftest.py` (allowlist, `_blocked_connect`, `network_guard`, `pytest_configure` snippet).
- The exact failure message produced by the guard for the TEST-NET-1 probe.
- The result of the loopback-permitted probe.
- The result of the `urllib` probe.
- The result of the opt-out marker probe.
- The two `--durations=0` summaries and their delta, with machine spec.

---

## 4. Failure Modes the Scenario Must Probe

1. **Module-level client constructed at import time** — a client built before the fixture runs may already have been created; confirm whether the guard catches its *subsequent* connects (it should, since `connect` is patched at the class level).
2. **IPv6 loopback** — confirm `::1` behaviour matches `127.0.0.1` behaviour (or note the gap).
3. **Unix-domain socket** — confirm whether `AF_UNIX` connects are affected.
4. **`connect_ex`** — confirm whether the non-raising variant is intercepted or bypasses the guard.
5. **DNS resolution** — confirm that a name-resolution call that never connects is not intercepted.
