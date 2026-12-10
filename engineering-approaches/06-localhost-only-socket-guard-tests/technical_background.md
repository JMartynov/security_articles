# Technical Background — Article #E06

**Topic:** Stopping Accidental Network Calls in Unit Tests with a Localhost-Only Socket Guard
**Source repository:** `JMartynov/mcp-fingerprints`
**Dossier compiled:** `2026-12-10`
**Verification policy:** Every symbol named below is quoted from `tests/conftest.py`. Any suite-runtime number is marked **[PLANNED — measure during lab run]**. Any behaviour of the guard (what it permits, what it raises, how it tears down) must be read from the file before it appears in prose.

---

## 1. Problem Statement

Test isolation is usually implemented as an *opt-in* per test: mock the client, stub the transport, install `responses`. Opt-in isolation fails in exactly the case it matters most — a transitive dependency constructs a client at import time and reaches a real endpoint, and the test still passes because the runner had egress. The engineering question is: *how do you make "no outbound network" a default property of the whole test suite, enforced at a layer every HTTP client shares, while still allowing a small number of explicitly-marked exceptions?*

---

## 2. The Chokepoint

Verified symbols in `tests/conftest.py`:

| Symbol | Role |
|:---|:---|
| `ALLOWED_HOSTS` | The loopback allowlist consulted by the guard. The exact membership (e.g. `localhost`, `127.0.0.1`, `::1`) must be read from the file, not assumed. **[RE-VERIFY exact entries.]** |
| `_blocked_connect` | The replacement `connect` callable. Raises when the destination is not in `ALLOWED_HOSTS`; the exact exception type and message format must be read from the file. **[RE-VERIFY exception class and message.]** |
| `network_guard` | The `autouse=True` pytest fixture that installs the monkeypatch before each test and removes it after. |
| `pytest_configure` | Registers the opt-out marker so a test can declare that it genuinely needs network, making the exemption an explicit, greppable line rather than an undocumented behaviour. |

**Why this layer:** `socket.socket.connect` is below `urllib`, `requests`, `httpx`, and essentially every vendor SDK's default transport. Patching at this layer means the guard does not need to know which library is in play — it catches the shared substrate.

---

## 3. The Design, Stated as Claims the Article Can Defend

1. **Default-on, not opt-in.** `autouse=True` on `network_guard` means an author cannot forget it. This is the entire editorial point of the pattern.
2. **Allowlist, not blocklist.** `ALLOWED_HOSTS` names what is permitted; everything else is rejected. A blocklist of known-bad destinations would be trivially bypassed and would go stale.
3. **Explicit exemption.** `pytest_configure` registers a marker; tests that need real network are marked, and the mark shows up in code review. An unmarked test that tries to leave the machine fails.
4. **Lowest shared layer.** The guard fires regardless of which client library the code under test uses, including SDKs the test author never looked at.

---

## 4. What the Article Must Not Claim

- **No invented suite counts.** "Blocks N calls across M tests" requires a measured run. Until then: **[PLANNED — measure during lab run]**.
- **No invented runtime overhead.** Any "adds ~X ms to the suite" figure must come from a measured before/after with machine spec and test count.
- **No implied coverage of every egress path.** `socket.socket.connect` does not intercept DNS lookups, Unix-domain sockets (design-dependent), or `connect` on non-standard socket types. The article must state what the guard *does not* cover.
- **No implied IPv6 completeness** without checking whether `ALLOWED_HOSTS` includes `::1`.

---

## 5. Facts to Re-Verify Before Publication

1. The exact literal contents of `ALLOWED_HOSTS`.
2. The exact exception class raised by `_blocked_connect` and the wording of its message.
3. Whether `network_guard` uses `monkeypatch` (teardown automatic) or a manual `unittest.mock.patch` with explicit teardown.
4. The exact marker name registered in `pytest_configure` and whether it is documented.
5. Whether the guard intercepts `connect` on `socket.socket` only, or also `create_connection` / `connect_ex`.
6. Whether Unix-domain sockets (`AF_UNIX`) are affected.
7. Whether the guard is installed at session scope or function scope, and what that means for module-level clients constructed at import time (a subtle and important point for the article — module-level clients may be built *before* the fixture runs).

---

## 6. Acceptance Criteria for the Drafted Article

- [ ] Every symbol named in prose exists in `tests/conftest.py`.
- [ ] The allowlist, exception class, and marker name are quoted from the file, not paraphrased from memory.
- [ ] The article explicitly names at least three egress paths the guard does **not** cover.
- [ ] Any suite-runtime figure carries machine spec, test count, and `as of YYYY-MM-DD`.
- [ ] Substack rendering verified: no pipe tables, no `<a><code>…</code></a>`, no `language-text` fences.
- [ ] The `mcp-fingerprints` mention count is `<= 3`.
- [ ] Any IP address used to demonstrate a blocked connection is drawn from a documentation-reserved block (RFC 5737) and labelled as such.
