# Plan — Article N01: Why 127.0.0.1 Is Not a Trust Boundary: Locking Down Localhost AI Bridges

- **Article ID:** `N01` *(Candidate #2 in `NEW_ARTICLE_CANDIDATES_TOP10_2026-12-27.md`)*
- **Track & Directory:** `mcp-vulnerabilities/39-hardening-localhost-ai-bridges/`
- **Target Audience:** `P3: Application Security (AppSec) Engineer` *(Secondary: `P9: Cloud / AI Gateway Infrastructure Engineer`)*
- **Target Length:** `~1,800 words`
- **Target Platforms:** `Substack` *(Primary)* → `Dev.to` → `Medium` | `Reddit` (`1x`: `r/cybersecurity`, no inline PNG, problem-first) | `Hacker News` (`Hardening localhost AI bridges against cross-origin command execution`)
- **Source Anchors:** `/Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities` (`src/mcp_vulnerabilities/daemon/bridge.py`, `src/mcp_vulnerabilities/cli/parser.py`, `src/mcp_vulnerabilities/cli/handlers/daemon.py`, `docs/debugger.js`, `tests/daemon/test_bridge*.py`, `tests/test_protocol_debugger_and_fuzzer.py`)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P3: Application Security (AppSec) Engineer` *(Secondary: `P9: Cloud / AI Gateway Infrastructure Engineer`)*
- **Kind of People & Stack:** Product/AppSec engineer owning design reviews, PR threat models, and local developer-tooling security across Python/TypeScript AI utilities, browser-based UIs (`localhost` / GitHub Pages), and local CLI companion daemons (`127.0.0.1`, `aiohttp`, `asyncio`, MCP `stdio`/`sse`/`streamable_http` transports).
- **Working Scenario:** An engineering team ships a web-based MCP debugger or AI workstation scanner that talks to a companion daemon bound to `127.0.0.1:8765`, assuming loopback binding keeps external websites out. During threat modeling, the AppSec reviewer realizes any open browser tab can probe `127.0.0.1` via cross-origin requests or DNS rebinding and trigger local `stdio` subprocess execution if `Origin`, `Host`, and capability flags are weak.
- **Active Task / Goal:** Approve or harden a browser-to-localhost companion bridge this week so developers keep one-click local UX without exposing arbitrary OS command execution to drive-by web pages.
- **Current Workflow & Pain Points:** Teams bind to `127.0.0.1`, add `Access-Control-Allow-Origin: *` (or naive `origin.startswith("http://localhost")`) to silence browser CORS errors, and skip `Host` header checks or capability opt-ins—leaving the bridge exposed to cross-origin `POST`s, `EventSource` session leaks, `http://localhost:3000.evil.com` prefix bypasses, and DNS rebinding.
- **How This Article Resolves It:** Breaks down the browser-to-localhost attack surface (`Origin`, DNS rebinding `Host`, challenge-token theft, and `stdio` spawning) and demonstrates the 6-gate defense-in-depth pattern implemented in `BridgeDaemon` (`mcp-vulnerabilities`), including strict tuple `Origin` parsing, `_explicit_origins` isolation, `_is_valid_host`, `_challenge_allowed`, and `allow_stdio_spawn` capability gating.
- **Concrete Before → After:**
  - **Before:** A local bridge bound to `127.0.0.1` with permissive CORS or an unauthenticated `/auth/challenge` lets any malicious tab or DNS-rebinding domain spawn `stdio` commands or read local scans.
  - **After:** The bridge enforces loopback binding, strict `(scheme, host, port)` `Origin` allowlisting, loopback `Host` header validation, constant-time `X-MCP-Bridge-Token` auth, challenge suppression on wildcard origins, and explicit `--allow-stdio-spawn` opt-in.

---

## 1. Core Idea & Value for Readers

Binding a local companion daemon to `127.0.0.1` stops remote network packets, not the user's own web browser. Any engineering team building a local AI bridge, MCP debugger, or IDE helper needs six concrete HTTP-layer gates—loopback-only binds, exact `Origin` tuple matching with fail-closed explicit allowlists, `Host` header validation against DNS rebinding, ephemeral session tokens, challenge suppression, and capability opt-ins—to prevent cross-origin RCE.

---

## 2. Opening Hook (2-Sentence Failure Mode, Third-Person / Real CVE Framing)

> Any browser tab a developer opens can send HTTP requests to `127.0.0.1`, turning a missing `Origin` or `Host` check on a local AI bridge into a drive-by command launcher—as `CVE-2025-49596` (MCP Inspector `< 0.14.1`) and `CVE-2026-62863` (MoLing `< 0.5.0`) proved in production. Gating process-spawning routes behind strict origin pinning, `Host` validation, and explicit opt-in flags separates developer convenience from a wormable local foothold.

- **Framing Check:** Grounded in verified published CVEs (`CVE-2025-49596`, `CVE-2026-62863`, `CVE-2026-77363`, `CVE-2026-95855`) and third-person AppSec architecture analysis. Zero fabricated first-person anecdotes.
- **Author Origin Note (after TL;DR in `article.md`):** Grounded in building `JMartynov/mcp-vulnerabilities` (an open-source MCP security scanner, local bridge daemon, and OSV advisory database).

---

## 3. Section-by-Section Outline (5 Sections)

1. **Why `127.0.0.1` Fails as a Trust Boundary:**
   - Explain the browser-to-loopback bridge pattern (static web dashboard or IDE UI talking to `http://127.0.0.1:<port>`).
   - Walk through the real CVE trail: `CVE-2025-49596` (MCP Inspector `< 0.14.1`, unauthenticated proxy spawning `stdio` commands), `CVE-2026-62863` (MoLing `< 0.5.0`, `Access-Control-Allow-Origin: *` exposing `/sse` `sessionId` to cross-origin `EventSource`), `CVE-2026-77363` (`obsidian-tc < 1.3.1`) and `CVE-2026-95855` (CircleCI MCP `< 0.17.0`, missing `Host`/`Origin` DNS-rebinding checks).
2. **Why Naive Loopback Defenses Break:**
   - `Access-Control-Allow-Origin: *` and why CORS headers alone do not stop simple `POST`s or `EventSource` reads.
   - String-prefix `Origin` checks bypassed by `http://localhost:3000.evil.com` or userinfo `http://127.0.0.1:8080@evil.com`.
   - DNS rebinding bypassing `Origin` checks entirely (`evil.com` TTL=0 → `127.0.0.1`, making the request same-origin with `Host: evil.com:8765`).
   - Silent default merging (`--cors-origins` accidentally leaving `localhost:*` active) and open `/api/v1/auth/challenge` endpoints handing tokens to untrusted local dev ports.
3. **Six-Gate Defense-in-Depth Architecture (`BridgeDaemon` Pattern):**
   - Diagram: `img/bridge-origin-gate.svg` / `img/bridge-origin-gate.png`.
   - Walk through each gate in `src/mcp_vulnerabilities/daemon/bridge.py` & `cli/parser.py`:
     1. Loopback bind invariant (`127.0.0.1` / `::1` only).
     2. `_parse_origin` + `_is_valid_origin` + `_explicit_origins` + `resolve_bridge_origins` (ordered deduplication, `None` vs `[]`).
     3. `_is_valid_host` (HTTP/1.1 mandatory `Host` loopback check, strict `[::1]` bracket/port parsing).
     4. Ephemeral `secrets.token_hex(16)` + `secrets.compare_digest` (`X-MCP-Bridge-Token`, query token restricted strictly to `/api/v1/debugger/events` SSE).
     5. Capability gating (`allow_stdio_spawn=False` by default) + `_challenge_allowed()` (disables `/api/v1/auth/challenge` unless non-wildcard origins are explicitly pinned).
     6. Bounded request bodies (`MAX_REQUEST_BODY_BYTES = 262144`), clamped timeouts, and secret redaction.
4. **Lab Demonstration, Trade-offs & Honest Limitations:**
   - Reproducible localhost lab script (`lab/`) contrasting a naive loopback bridge against `BridgeDaemon`'s `403`/`401` rejections.
   - Comparison table (`comparison.md`) covering `@modelcontextprotocol/inspector`, `docker/mcp-gateway`, `snyk/agent-scan`, `cisco-ai-defense/mcp-scanner`, and `BridgeDaemon`.
   - **Honest limitations:** `Origin`/`Host` only police browser contexts (another local OS process or `curl` can omit/spoof them); default `http://localhost:*` trust when `allow_stdio_spawn=False` trusts sibling local dev servers unless `--cors-origins` is pinned; `mcp-vuln bridge` CLI intentionally omits `--allow-stdio-spawn` (only `python -m mcp_vulnerabilities.daemon.bridge` exposes it); read-only `/health` and `/api/v1/scan` rely on `Origin`/`Host` rather than `X-MCP-Bridge-Token`.
5. **Defenses & What to Do on Monday:**
   - **Step 1 (5 mins — Audit):** Check existing local bridges for wildcard binds (`0.0.0.0`), `Access-Control-Allow-Origin: *`, and unvalidated `Host` headers; run `mcp-vuln audit` / probe your local bridge with an untrusted `Origin` and `Host` header.
   - **Step 2 (30 mins — Lock):** Pin exact origins (`--cors-origins https://...` or `""`), enforce `Host` loopback validation, require a per-boot `X-MCP-Bridge-Token`, and keep process-spawning routes disabled by default.
   - **Step 3 (Ongoing — Enforcement):** Add regression tests for origin-prefix/userinfo spoofing, DNS-rebinding `Host` headers, challenge suppression, and `stdio` spawn rejection to CI (mirroring `tests/daemon/test_bridge*.py` and `tests/test_protocol_debugger_and_fuzzer.py`).

---

## 4. Multi-Platform Formatting Pre-Check

- **Substack (Primary):** Subtitle `<= 255` chars; convert Markdown comparison table to bullet list or PNG via `render_substack.py`; no `<a><code>...</code></a>`; 5 `substack_tags` in YAML frontmatter.
- **Dev.to (Cross-post 1):** Title `<= 128` chars; max 4 lowercase alphanumeric tags (`^[a-z0-9]+$`, e.g., `security`, `appsec`, `python`, `mcp`); set `canonical_url` to Substack.
- **Medium (Cross-post 2):** No Markdown pipe tables (convert to PNG or bullet lists via `render_medium.py`); no nested lists; watch `>=` and short `<25`-char `<li>` traps; set `canonical_url` to Substack.
- **Reddit (`r/cybersecurity`, 1x only):** Problem-first framing, zero inline PNG uploads (link GitHub `blob/main/...` if referencing image), `< 10%` self-promo, max `1x/week`.
- **Hacker News:** Title `<= 80` chars: `Hardening localhost AI bridges against cross-origin command execution` (`67` chars).
- **Social:** LinkedIn `<= 3,000` chars; X `<= 280` chars, max 2 hashtags (`#AppSec #MCP`).

---

## 5. GitHub Repositories & Standards to Reference

- **Promoted Repos (`<= 3` mentions total):**
  - [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
  - [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) *(footer)*
- **External References & CVEs:**
  - `CVE-2025-49596` / `GHSA-7f8r-222p-6f5g` (`modelcontextprotocol/inspector < 0.14.1`)
  - `CVE-2026-62863` / `GHSA-qpgh-hp5g-4vwp` (`gojue/moling < 0.5.0`)
  - `CVE-2026-77363` / `GHSA-pqh8-4pj7-32xx` (`The-40-Thieves/obsidian-tc < 1.3.1`)
  - `CVE-2026-95855` / `GHSA-jwj7-74jh-p5c4` (`CircleCI-Public/mcp-server-circleci < 0.17.0`)
  - `CVE-2026-77283` / `GHSA-mx6p-3fg7-v6pj` (`es617/obsidian-sync-mcp < 0.5.7`)
  - Parallel tools: `modelcontextprotocol/inspector`, `docker/mcp-gateway`, `snyk/agent-scan`, `cisco-ai-defense/mcp-scanner`
  - Standards: Fetch Standard (CORS / `Origin`), RFC 9110 (`Host` header), CWE-346 (Origin Validation Error), CWE-350 (Reliance on Reverse DNS Resolution / DNS Rebinding), CWE-942 (Permissive Cross-domain Policy), OSV Schema `1.6.0`.

---

## 6. Local Files in This Article Folder

- [`plan.md`](plan.md) — This editorial plan.
- [`technical_background.md`](technical_background.md) — Verified technical dossier from live repositories.
- [`comparison.md`](comparison.md) — Competitive comparison matrix for localhost AI bridges and MCP security boundaries.
- [`publishing.md`](publishing.md) — Platform metadata, submission tracker, and Step 8 review log.
- [`lab/`](lab/) — Standalone reproducible lab scripts and `observed_outputs.md`.
- [`img/`](img/) — Architecture diagram (`bridge-origin-gate.svg`, `bridge-origin-gate.png`) and Stage 2 terminal screenshots.
- `scenario_report.md` / `article.md` — To be generated in Stage 2 after `labrunner` verification and Gemini review rounds.
