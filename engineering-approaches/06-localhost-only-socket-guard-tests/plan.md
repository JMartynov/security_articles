# Plan — Article #E06: Stopping Accidental Network Calls in Unit Tests with a Localhost-Only Socket Guard

- **Article ID:** `#E06`
- **Track & Directory:** `engineering-approaches/06-localhost-only-socket-guard-tests/`
- **Target Audience:** `P4: DevSecOps / CI-CD Pipeline Architect` *(Secondary: `P2: Product / Feature Developer`)*
- **Target Length:** `~1,800 words`
- **Target Platforms:** `Substack` (primary), `Medium`, `Dev.to`, `Hacker News / Reddit`, `LinkedIn / X`
- **Source Anchors:** `JMartynov/mcp-fingerprints` — `tests/conftest.py` (`ALLOWED_HOSTS`, `_blocked_connect`, `network_guard`, `pytest_configure`)
- **Category:** Testing & Quality Gates
- **Score:** `34/40`

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P4: DevSecOps / CI-CD Pipeline Architect`
- **Secondary Persona:** `P2: Product / Feature Developer`
- **Kind of People & Stack:** Engineers who own test hygiene for a Python repo that talks to the internet at runtime — HTTP clients, SaaS SDKs, package registries. They run `pytest` in CI on ephemeral runners with no egress policy, and they have been burned by a suite that passed on a developer laptop because the developer happened to be online.
- **Working Scenario:** A unit test passes locally and fails in CI, or worse: passes in CI because the runner *does* have egress and silently hits a real endpoint. Nobody notices until the day the endpoint changes shape, or the day a security reviewer asks whether the test suite makes outbound calls at all.
- **Active Task / Goal:** Guarantee that `pytest` cannot reach a non-localhost destination, by default, for every test — without asking each test author to remember a fixture.
- **Current Workflow & Pain Points:** Per-test `mock.patch` is opt-in and forgettable. `responses` / `requests-mock` only cover `requests`. A vendored SDK that uses `urllib` slips through. Blocking at the HTTP layer misses `socket.connect` calls made below it. Blocking at the DNS layer still permits a raw-IP `connect`. And a guard that is too aggressive breaks the tests that legitimately need a loopback fixture server.
- **How This Article Resolves It:** `tests/conftest.py` installs an `autouse=True` fixture (`network_guard`) that monkeypatches `socket.socket.connect` and routes every call through `_blocked_connect`, which consults `ALLOWED_HOSTS` and raises for anything that is not loopback. `pytest_configure` registers the opt-out marker so the rare legitimate case can be exempted explicitly and visibly.
- **Concrete Before → After:**
  - **Before:** Outbound calls happen invisibly, layer-dependently, and only in some test runs. Flakes correlate with network weather.
  - **After:** Any non-localhost `socket.connect` fails the test that attempted it, with a message naming the destination — at the lowest layer every HTTP client shares, regardless of which library made the call.

---

## 1. Core Idea & Value for Readers

The transferable pattern is **enforce the invariant at the narrowest chokepoint, by default, for everyone**. `socket.socket.connect` is the chokepoint that `urllib`, `requests`, `httpx`, and most vendor SDKs eventually hit. Making the guard `autouse=True` converts test hygiene from an opt-in discipline into an automatic property of the suite — and the explicit marker for exemptions turns "we need network here" into a reviewable diff line instead of an undocumented exception.

---

## 2. Opening Hook (Third-Person / Hypothetical Guardrail)

> "Consider a CI pipeline architect who discovers that a 'unit' test suite has been quietly making real HTTPS calls for months — not because anyone wrote a network test, but because a transitive SDK client was constructed at import time and used whatever the default transport happened to be. The suite was green. It was also not a unit test suite."

- **Framing Check:** Keep this as an explicit hypothetical ("Consider a CI pipeline architect…") or cite a real published post-mortem with a URL. Do **not** invent a first-person anecdote ("I once found 40 tests hitting the network…") for an event that did not happen to the author. Do not assert a count of network calls in the `mcp-fingerprints` suite unless it is measured in the lab.

---

## 3. Section-by-Section Outline

1. **The problem: opt-in isolation fails silently.** Why per-test mocking and library-specific interceptors leave gaps, and why the failure mode is a *green* suite rather than a red one.
2. **Why the obvious fixes fail.** Patching `requests` misses `urllib`. Patching DNS misses raw-IP connects. A blanket `socket` ban breaks legitimate loopback fixture servers. Making the guard opt-in reintroduces the original problem.
3. **The architecture.** `ALLOWED_HOSTS` defines the loopback set; `_blocked_connect` is the replacement `connect` that raises with a useful message; `network_guard` is the `autouse=True` fixture that installs it; `pytest_configure` registers the opt-out marker so an exemption is an explicit, greppable test attribute. Discuss where the monkeypatch is applied and when it is torn down.
4. **Trade-offs, edge cases, and verification.** Loopback between IPv4 and IPv6 (`127.0.0.1` vs `::1`); Unix-domain sockets (do they bypass the guard?); the difference between blocking `connect` and blocking name resolution; how to prove the guard actually fires (a defensive test that tries to connect to a documentation-reserved address and expects `pytest.fail`); the cost of the monkeypatch on suite runtime.
5. **Takeaways / Monday-morning checklist.** Add the fixture, define the loopback allowlist, register the marker, write the "does the guard fire?" test, and audit for `connect`-like entry points the guard does *not* cover.

---

## 4. Multi-Platform Formatting Pre-Check

- **Substack (`substack-publish`, PRIMARY):**
  - Subtitle `<= 255` characters (draft: **133 chars** — verified).
  - **No Markdown pipe tables** — the before/after comparison must be prose bullets or a fenced block.
  - **No `<a><code>…</code></a>`** link-wrapped code spans.
  - **No `language-text` fenced blocks** — use `python`, `bash`, `toml`, or leave the fence untagged.
  - No raw `<pre><code>` reliance.
  - **Reserved-address hygiene:** any `192.0.2.x` (TEST-NET-1) or `198.51.100.x` (TEST-NET-2) address used to demonstrate the guard must be labelled as a documentation-reserved range, not a real target.
- **Medium (`medium-publish`):** No pipe tables; no nested lists; run `render_medium.py` before staging.
- **Dev.to (`devto-publish`):** Title `<= 128` chars (draft title is **88 chars** — ok); tags `^[a-z0-9]+$`, max 4 (planned: `testing`, `pytest`, `python`, `devops`).
- **HN / Reddit (`hn-reddit-publish`):** HN title `<= 80` chars — use a shortened variant; Reddit may carry the GFM table version.
- **Social (`social-publish`):** LinkedIn `<= 3,000`; X `<= 280` per post, max 2 hashtags.

---

## 5. GitHub Repositories & Standards to Reference

- **Source repo (one mention):** `JMartynov/mcp-fingerprints`.
- **External references / standards:**
  - `pytest` documentation for `autouse=True` fixtures, `pytest_configure`, and `pytest.mark` registration.
  - CPython `socket` module documentation for `socket.socket.connect` and `socket.getaddrinfo`.
  - RFC 2606 (reserved TLDs) and RFC 5737 (TEST-NET-1/2/3 documentation addressed blocks) — the correct address space for demonstrating a blocked connection.
  - `unittest.mock.patch` / `monkeypatch` teardown semantics — relevant to why the guard does not leak between tests.

---

## 6. Local Files in This Article Folder

- `plan.md` — This editorial plan.
- `technical_background.md` — Verified symbol dossier from `mcp-fingerprints`.
- `scenario_report.md` — Reproducible lab outline and metrics to capture.
- `lab/README.md` — Reproduction commands and script plan.
- `img/README.md` — Diagram and screenshot specifications.
- `publishing.md` — Substack metadata, checklist, and status.
