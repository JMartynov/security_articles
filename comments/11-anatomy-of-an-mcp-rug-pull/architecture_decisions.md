# Architectural Decisions: Hash Placement & Connect-Time Trust Model

- **Date:** `2026-12-14`
- **Context:** Follow-up questions from Dev.to Article #11 ([Comment #1814244](https://dev.to/ivan_martynov/anatomy-of-an-mcp-rug-pull-tool-description-poisoning-without-schema-changes-pc0) & `#1814319`), `mcp-fingerprints` (`Task 107`), and `mcp-vulnerabilities` (`Task 172`).

---

## Decision 1 — Where Do Nested Properties, `enum`, `default`, and `annotations` Go?

### Proposals Evaluated
| Option | What Goes in `canonical_hash` | What Goes in `description_hash` | Pros | Cons |
|---|---|---|---|---|
| **A. Fold Everything into `canonical_hash`** | `name`, all recursive `inputSchema` / `outputSchema` fields, nested descriptions, `enum`, `default`, `annotations` | Top-level `description` only | Single hash catches everything | Poisoned nested docs look like breaking schema changes; breaks Layer-1 `toolset_canonical_hash` catalog matching on harmless doc edits |
| **B. Fold All Nested Fields + `enum`/`default`/`annotations` into `description_hash`** | Top-level `name`, `type`, `required`, flat property types | Top-level + nested descriptions, `enum`, `default`, `annotations` | Keeps `canonical_hash` minimal | Mixes structural value constraints (`enum`, `default`, nested `properties` types) into an instruction-text hash |
| **C. Structural vs. Instruction Split (CHOSEN)** | **Recursive wire & validation contract:** `name`, `outputSchema`, recursive `inputSchema` (`type`, `required`, nested `properties`, `items`, `anyOf`/`oneOf`/`allOf`, `enum`, `default`, `format`) — **stripping all `description`/`title`/`examples` prose** | **Recursive instruction & hint surface:** top-level `description`, all recursive `properties.*.description` / `title` / `examples`, and `annotations` (`readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint`) | Clean semantic boundary: wire/constraint changes flip `canonical_hash`; prose/hint poisoning flips `description_hash`; preserves `canonical_hash` stability across benign doc edits | Requires updating `canonicalizer.py` to strip prose recursively when building `canonical_payload` and collect recursive prose + `annotations` into `description_hash` |

### Final Decision (Option C)
Adopt **Option C**:
- **`canonical_hash`** = pure recursive structural/validation contract (`enum`, `default`, nested `properties`, `items`, `anyOf`/`oneOf`/`allOf`, without prose).
- **`description_hash`** = complete recursive instruction & hint surface (top-level `description`, nested `properties.*.description`/`title`/`examples`, plus `annotations`).
- **Why:** Matches the mental model AppSec reviewers expect in CI diffs: a poisoned nested parameter doc or flipped `destructiveHint` surfaces unambiguously as **instruction-surface drift** (`description_hash`), while a changed `enum` value or nested parameter type surfaces as a **schema contract change** (`canonical_hash`). Also satisfies OWASP MCP03:2025's requirement to treat `annotations` as untrusted hints and hash the full tool definition.

---

## Decision 2 — Connect-Time Source of Truth (Committed Lockfile vs. Server-Presented Signed Baseline)

### Proposals Evaluated
| Option | Source of Truth | Pros | Cons |
|---|---|---|---|
| **A. Committed Repo Lockfile Only** | Local `.mcp.lock.json` in repo | Simple, zero external trust needed | Breaks immediately when a legitimate hosted/SaaS MCP server ships an update between repo deploys |
| **B. Server-Presented Signed Baseline Only** | Manifest served by remote MCP endpoint | Allows dynamic server updates | If the remote server is compromised (or self-signs), it can serve a poisoned baseline unless verified against an independent pinned identity |
| **C. Two-Tier Hybrid Trust Model (CHOSEN)** | **(1) Client-side / org-approved lockfile** (stored *outside* agent-writable dirs) for local `stdio` servers and strict-pinning teams; **(2) Sigstore OIDC-verified publisher attestation** (pinned by publisher repo/identity in org policy, reusing `mcp_vulnerabilities/attestation/verifier.py` + `models.py:sigstore`) for hosted servers that update between deploys | Stops agent self-tampering, works offline/pinned for `stdio`, and supports legitimate hosted server upgrades without trusting an unverified remote endpoint | Slightly more setup for hosted server publishers (must publish a Sigstore bundle alongside releases) |

### Final Decision (Option C)
Adopt **Option C** (Two-Tier Hybrid Trust Model):
1. Store local baselines **outside the agent's writable workspace tree** so a compromised agent cannot overwrite its own lockfile.
2. For `stdio` / pinned servers, verify connect-time `tools/list` (`canonical_hash` + `description_hash`) against the **org/client-side lockfile**.
3. For dynamic hosted servers, allow updates between deploys **only** when accompanied by a **Sigstore keyless OIDC bundle** (`sigstore >= 3.0.0`, already in `mcp_vulnerabilities/attestation/verifier.py`) whose issuer/identity matches the org's pinned publisher policy—never a self-asserted baseline from the remote server alone.
4. Surface human-auditable text diffs on any `description_hash` change, plus differential canonicalizer fuzzing (zero-width/bidi/NFC/homoglyphs) and length bounds against client truncation.

---

## Hardening Refinements (3-Turn Gemini Architecture Review, `2026-12-14`)

1. **Explicit `canonicalizer_version: "2.0.0"`:** Version all signatures and baselines explicitly (`data/fingerprints` migration) so v1 → v2 hash changes remain auditable.
2. **Path/Role-Aware `description_hash` + Relocation Diffing:** Bind every extracted instruction string to its JSON path/role (`tool.description`, `param:foo.description`, `annotation:<key>`) so pure moves flip `description_hash`, while the diff layer matches identical normalized strings across paths to report `"Instruction relocated from X to Y"`.
3. **Mid-Session & Anti-Rollback Enforcement:** Pair connect-time verification with `notifications/tools/list_changed` re-verification, `server_id` binding, and a monotonic `version` floor to prevent rollback to older signed-but-vulnerable releases.
4. **Canonicalizer Fuzzing & Non-Writable Baselines:** Normalize only JSON key order and line-ending/trailing whitespace—never strip zero-width/bidi/homoglyphs silently (flip `description_hash` + lint); enforce `--baseline-dir` / `--lockfile` outside the agent's writable tree via `Path.resolve()`.

---

## Deeper Code Fact-Check (`2026-12-14`)

Verified every Decision 1 & Decision 2 assumption directly against the implementation:

1. **`verify_sigstore_bundle` Fail-Open Fallback (`mcp_vulnerabilities/attestation/verifier.py:88-116`):**
   - **Fact:** When `sigstore` is unavailable (`_load_sigstore() is None`) and no `manifest.json` exists in `target_path.parent`, `verify_sigstore_bundle` defaults `verified = True` (`"Sigstore unavailable; verified target SHA-256 digest"`).
   - **Required Fix for Decision 2:** Tier 2 hosted-server verification **must** pass a strict `require_sigstore=True` flag (fail-closed) rather than reusing the default fallback.
2. **Proxy Notification & Transport Scope (`mcp_vulnerabilities/proxy/interceptor.py:113-120`):**
   - **Fact:** `McpStdioProxy.process_server_line` only calls `inspect_response` when `"result" in msg or "error" in msg`, so JSON-RPC notifications (`notifications/tools/list_changed`, which carry `"method"` and no `"result"`/`"error"`) bypass inspection today. Additionally, `McpStdioProxy` only wraps `stdio` subprocesses, not Streamable HTTP/SSE hosted servers.
   - **Required Fix for Decision 2:** Intercept `notifications/tools/list_changed` in `process_server_line` AND enforce Tier 2 verification in the HTTP/SSE prober/gateway layer as well as `stdio`.
3. **`mcp-fingerprints` `sigstore` Field (`mcp_fingerprints/models.py:317,402`):**
   - **Fact:** `sigstore` is stored and serialized in `models.py` only; no verification logic exists in `mcp-fingerprints/src/` yet.
4. **String `default` / `enum` Nuance (Decision 1 Option C):**
   - **Fact:** Under Option C, `default` and `enum` live in `canonical_hash`. A prompt-injection string hidden inside `"default"` still flips `canonical_hash` (caught, though surfaced as schema drift), and must also be extracted by `ThreatEngine._extract_surfaces` for heuristic/YARA detection.
5. **Practical Accessibility & Same-UID Threat Boundary (`2026-12-14` Gemini Turn 1–2):**
   - **Lockfile Resolution Order:** `--lockfile` / `MCP_LOCKFILE_PATH` → read-only MDM/system path (`/etc/mcp-security/`) → user state dir (`~/.local/share/mcp-fingerprints/`) → workspace lockfile (explicitly flagged `workspace_unprotected`). Do not oversell user-owned dirs (`~/.local/share/...`) as a security boundary against a same-UID agent; real tamper resistance relies on MDM/root-owned files, CI branch protection, or pre-fetched offline catalogs (`passports.json.gz`).
   - **Remote Hosted Servers Without Sigstore:** Because most third-party hosted MCP servers do not publish Sigstore OIDC bundles today, **client/org-captured `tools/list` hash baselines + TLS/OAuth endpoint pinning + drift quarantine** is the universal Tier 2 baseline, with Sigstore OIDC bundles (`require_sigstore=True`) as an optional stronger assurance layer when available.

---

## Decision 3 — Multi-MCP & Cross-OS Lockfile Architecture (`2026-12-14` Gemini Turn 1–2)

Supporting **15+ MCP clients** (Claude Desktop, Cursor, Claude Code, VS Code, Windsurf, Cline, Roo Code, Zed) across **macOS, Linux, Windows, and WSL2** is feasible **only with a Two-Level Split** implemented once in a shared `mcp_fingerprints.lockfile` module (consumed by both `snapshot_diff.py` and `mcp-vulnerabilities`):

1. **Level 1 — Portable Server Contract Lockfile (`.mcp.lock.json`):**
   - Keyed by portable server identity (`package_purl`/version or normalized `https://...` origin) + `canonicalizer_version: "2.0.0"`, storing `canonical_hash` and `description_hash`.
   - Contains **zero OS-specific `$HOME` / `C:\Users\...` paths** and **redacts `env` values by default**, so teams on macOS, Linux, Windows, and WSL2 share one clean Git/CI lockfile without diff churn or secret leaks.
2. **Level 2 — Host / OS Client-Binding Index:**
   - Resolved in precedence order: `--lockfile` / `MCP_LOCKFILE_PATH` → read-only MDM/system path (`/etc/mcp-security/`, `/Library/Application Support/MCP-Security/`, `%ProgramData%\MCP-Security\`) → user state dir (`platformdirs` / XDG) → workspace lockfile (flagged `workspace_unprotected`).
   - Keyed by the collision-free tuple **`(client_id, scope, project_id, server_name)`**, so `"filesystem"` in Claude Desktop (global) vs. Project A vs. Project B never collides.
   - Normalizes Windows/WSL2 paths (`/mnt/c/...` ↔ `C:/...`, case-insensitive drive/filesystem rules, symlinks) and runs fleet sweeps from a neutral `cwd` so `cwd=$HOME` never double-counts `~/.cursor/mcp.json`.
