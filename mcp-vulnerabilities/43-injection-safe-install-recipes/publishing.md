# Publishing & Metadata — Article N08: Stop Turning MCP Catalog Entries Into Shell RCE: Safe Install Recipes in Python

## 1. Editorial Metadata

| Field | Value |
|:---|:---|
| **Article ID** | `N08` *(Candidate #24 in `reports/NEW_ARTICLE_CANDIDATES_TOP10_2026-12-27.md`)* |
| **Title (Primary / Dev.to / Substack / Medium)** | Stop Turning MCP Catalog Entries Into Shell RCE: Safe Install Recipes in Python |
| **Hacker News Title (`<= 80` chars)** | Safe install recipes for MCP registries: stopping shell RCE in docs *(67 chars)* |
| **Folder** | `mcp-vulnerabilities/43-injection-safe-install-recipes/` |
| **Draft File** | [`article.md`](article.md) |
| **Plan File** | [`plan.md`](plan.md) |
| **Technical Background** | [`technical_background.md`](technical_background.md) |
| **Comparison File** | [`comparison.md`](comparison.md) |
| **Scenario Report** | [`scenario_report.md`](scenario_report.md) |
| **Primary Persona** | `P3: Application Security (AppSec) Engineer` *(Secondary: `P8: Open-Source MCP Server Maintainer`)* |
| **Target Word Count** | ~1,800 words (`1,859` total words) |
| **Current Status** | `Ready` (`Planned` → `Draft` → `Review` → `Ready` → `Published`) |
| **Canonical URL** | `-` *(Dev.to primary once published)* |
| **Dev.to Tags (max 4, `^[a-z0-9]+$`)** | `appsec`, `devsecops`, `python`, `mcp` |
| **Substack Tags (5)** | `AppSec`, `DevSecOps`, `Python`, `Model Context Protocol`, `Supply Chain Security` |
| **Social Copy (X, `<= 280` chars, max 2 tags)** | Validate ecosystems, reject `$(...)` and floating tags, and refuse "safe" install snippets on vulnerable versions before rendering CLI or HTML docs. #AppSec #DevSecOps |

---

## 2. Platform Distribution & Submission Tracker

| Platform | Role | Status | Publication Date | Published URL | Notes / Platform Rules |
|:---|:---|:---:|:---:|:---|:---|
| Dev.to | Primary Home | Planned | - | - | Title `<= 128` chars; 4 lowercase tags (`appsec`, `devsecops`, `python`, `mcp`); set `canonical_url` first |
| Substack | Cross-post #1 | Planned | - | - | Subtitle `<= 255` chars; convert tables to PNG/bullets via `render_substack.py`; no `<a><code>`; `canonical_url` → Dev.to |
| Medium | Cross-post #2 | Planned | - | - | Set `canonical_url` → Dev.to; convert tables via `render_medium.py`; no nested lists |
| Hacker News | Aggregator | Planned | - | - | Title: `Safe install recipes for MCP registries: stopping shell RCE in docs` (`67c`) |
| Reddit (`r/cybersecurity`) | Community (`1x`) | Planned | - | - | No inline PNG upload (link GitHub `blob/main/...` if needed); problem-first; `<10%` promo; `<= 1x/week` |
| LinkedIn / X | Social | Planned | - | - | LinkedIn `<= 3,000` chars; X `<= 280` chars, max 2 hashtags; attach `img/safe-recipe-pipeline.png` |

---

## 3. Pre-Publication Quality Checklist (per `AGENT.md`)

- [x] Hook and TL;DR are in the first 150 words (2-sentence failure-mode hook, no fabricated "I" stories)
- [x] Top Author Origin Note right after TL;DR linking `JMartynov/mcp-vulnerabilities`
- [x] Follows [`plan.md`](plan.md) `Persona & Problem-Fit Card` (`P3` / `P8`) and passes Persona Swap Test
- [x] Every CLI command, flag, and code symbol verified against current `mcp-vulnerabilities` repo (`technical_background.md`)
- [x] Live `labrunner` zero-mount scenario run and recorded in `scenario_report.md` with terminal screenshots (`img/`)
- [x] `img/safe-recipe-pipeline.svg` and `img/safe-recipe-pipeline.png` included and verified
- [x] Only `JMartynov/mcp-fingerprints` and `JMartynov/mcp-vulnerabilities` promoted (`<= 3` mentions)
- [x] Parallel tools named fairly using [`comparison.md`](comparison.md) (`docker/mcp-gateway` omitted as `archived=true`)
- [x] Honest limitations stated clearly (POSIX-only `shlex.quote`, defense-in-depth char denylist vs formal shell grammar, Docker custom registry `:`, Go `/vN` heuristic, strict `v?X.Y.Z` semver-only downgrade check, env key syntax vs semantic env vars, pinning vs upstream artifact verification)
- [x] All PoCs harmless (local validation only, no external targets or secrets)
- [x] Volatile counts carry `as of 2026-12-29` qualifier
- [x] Extended Bottom Invitation Footer present at the bottom of `article.md`

---

## 4. Step 8 Gemini Review Log

- **Step 4 Pre-Draft Rounds 1–3 (`https://gemini.google.com/app/a1973a5abe89b710`, model `Авто`/`Auto`, `2026-12-29`):**
  - Round 1 (Fact-Check): Surfaced POSIX-only `shlex.quote` scope, Docker `:` custom registry port constraint, Go `/vN` heuristic, bounded `_parse_simple_semver`, env key syntax vs `LD_PRELOAD`/`NODE_OPTIONS`/`PYTHONPATH`, and `html.escape` vs `javascript:` URLs.
  - Round 2 (`P3`/`P8` Fit): Confirmed Persona Swap Test (`>70%` break for CISO, `~55%` for Feature Dev); reframed hook around the catalog/portal builder and added concrete Monday `grep` pattern + optional JS parity note for `P8`.
  - Round 3 (Style & Outline): Locked 5-section pacing, transitions, and bounded security claims.
- **Step 8 Final Review (`https://gemini.google.com/app/751265980c2a634a`, model `Авто`/`Auto`, `2026-12-29`):**
  - **Round 1 (Customer, Hook & Structure) — Attempt 1:** `VERDICT: APPROVED` (applied 3 `NON-BLOCKING` polishes: `one-line template`, leading-dash clarity, `- [ ]` Monday checklist).
  - **Round 2 (Readability, Style & Flow) — Attempt 1:** `VERDICT: APPROVED` (applied crisp 2-sentence opening hook split).
  - **Round 3 (Technical Accuracy, Screenshots & Compliance — 3 PNGs attached) — Attempt 1:** `VERDICT: CHANGES_REQUIRED` (1 `BLOCKING` + 2 `NON-BLOCKING`: added explicit `sed -n "1,24p"`, `tail -n 23`, and `uv run pytest tests/test_install_recipes.py -v` commands, `v1.8.40` / `ca16124c` / `as of 2026-12-29` qualifiers, and `claude_desktop` + synthetic `sha256:aaaa...` alignment notes).
  - **Round 3 — Attempt 2:** `VERDICT: APPROVED`.
