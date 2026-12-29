# Publishing — Article #N06: Normalizing 24 AI Client Configs—and Patching YAML, TOML, and JSONC Losslessly

- **Article ID:** `#N06` *(Candidate `#27 + #3`, Wave 6)*
- **Track & Directory:** `engineering-approaches/23-multi-client-schema-normalization-cst-patching/`
- **Primary Platform:** `Medium`
- **Status:** `Ready`
- **Date:** `2026-12-29`

---

## 1. Platform Metadata & Frontmatter Contract

| Field | Value | Constraint Check |
|:---|:---|:---|
| Title | `Normalizing 24 AI Client Configs—and Patching YAML, TOML, and JSONC Losslessly` | `81` chars (`<= 128` Dev.to limit) |
| Subtitle | `Read-path adapters across 24 MCP client schemas paired with ruamel.yaml, tomlkit, and patch_jsonc for comment-preserving writes.` | `126` chars (`<= 255` Substack limit) |
| Dev.to Tags | `python`, `devops`, `yaml`, `security` | `4` tags, lowercase alphanumeric (`^[a-z0-9]+$`) |
| Substack Tags | `Python`, `DevOps`, `Platform Engineering`, `Security`, `Tooling` | `5` tags under `substack_tags` |
| X Hashtags | `#PlatformEng`, `#Python` | `2` tags max; post `<= 280` chars |
| Required Visual | `img/cst-patch-matrix.png` (from `img/cst-patch-matrix.svg`) | Verified via `cairosvg` |

### Planned Frontmatter (`article.md`)

```yaml
---
title: Normalizing 24 AI Client Configs—and Patching YAML, TOML, and JSONC Losslessly
subtitle: Read-path adapters across 24 MCP client schemas paired with ruamel.yaml, tomlkit, and patch_jsonc for comment-preserving writes.
devto_tags: [python, devops, yaml, security]
substack_tags: [Python, DevOps, Platform Engineering, Security, Tooling]
x_hashtags: [PlatformEng, Python]
references_verified: 2026-12-27
---
```

---

## 2. Platform Distribution & Rollout Order

1. **Medium (Primary Home):**
   - Publish first and capture the canonical Medium URL before cross-posting.
   - Convert via `scripts/publish/render_medium.py`.
   - Formatting guards: **zero Markdown pipe tables**, **zero nested lists**, avoid raw `>=` traps inside short `<li>` tags, keep `<li>` items `>= 25` chars where needed, and upload `img/cst-patch-matrix.png` (plus Stage 2 `labrunner` terminal PNG).
2. **Dev.to (Cross-Post #1):**
   - Set `canonical_url` to the Medium URL.
   - Use `devto_tags: [python, devops, yaml, security]`, include `img/cst-patch-matrix.png`, and include the repository link + AI/author note per `devto-publishing` rules.
3. **Substack (Cross-Post #2):**
   - Set canonical URL to the Medium URL.
   - Subtitle `126 / 255` chars; zero Markdown pipe tables; zero `<a><code>...</code></a>` wrappers; zero `language-text` code fences; 5 `substack_tags`.
4. **Reddit (`1x` — `r/devops`):**
   - Post once to `r/devops` only (no multi-sub spam).
   - Lead with an explicit top affiliation disclaimer naming `JMartynov/mcp-vulnerabilities` and `JMartynov/mcp-fingerprints`.
   - Make the Reddit post self-contained (GFM tables allowed on Reddit) and attach `img/cst-patch-matrix.png`.
5. **Hacker News:** `Skip` (per Wave 6 distribution matrix in `reports/NEW_ARTICLE_CANDIDATES_TOP10_2026-12-27.md`).
6. **Social (LinkedIn & X):**
   - **LinkedIn (`<= 3,000` chars):** Engineering breakdown of the read-normalization + CST-write split with `img/cst-patch-matrix.png`.
   - **X (`<= 280` chars):** *"Normalize 24 AI client schemas on read; patch YAML, TOML, and JSONC without dropping a single comment. #PlatformEng #Python"* (`125` chars + link).

---

## 3. Pre-Publication Checklist

- [x] `plan.md`, `comparison.md`, `technical_background.md`, `publishing.md` scaffolded (`2026-12-27`).
- [x] `lab/` standalone comparison scripts written and verified locally (`2026-12-27`).
- [x] `img/cst-patch-matrix.svg` and `img/cst-patch-matrix.png` generated and visually inspected (`2026-12-27`).
- [x] Stage 2A: Executed `labrunner` verification in isolated zero-mount Lima VM `lab-n06` (`vm_type="vz"`, `mounts=[]`) against PyPI `mcp-vulnerabilities==1.8.34` and `mcp-fingerprints==1.6.8`; saved `scenario_report.md` and terminal SVG/PNGs (`2026-12-29`).
- [x] Drafted `article.md` following `AGENT.md` §2–§4 (Top Origin Note, `P5/P4` Persona Fit, honest JSON quarantine boundary, Extended Bottom Invitation Footer, zero pipe tables, zero nested lists).
- [x] Completed Step 4 (3 pre-draft rounds) and Step 8 Gemini review (`Auto` model + all 3 PNGs pasted via `<canvas>` `toBlob` + `ClipboardEvent`, `VERDICT: APPROVED` across Rounds 1, 2, and 3 on `2026-12-29`).
- [ ] Update `docs/ARTICLE_EXECUTION_PLAN.md` and `reports/README.md` when staging/publishing.

---

## 4. Step 8 Review Log

| Round | Reviewer | Focus | Outcome |
|:---:|:---|:---|:---|
| Step 4 (R1–R3) | Gemini (`Auto`) | Pre-draft fact-check, `P5/P4` Persona Swap Test, and style/word-budget polish | `Pass` (locked BOM->TOML order, `args` expandvars vs. `env` redaction, `.jsonc` quarantine caveat) |
| Step 8 Round 1 (Attempt 1) | Gemini (`Auto`) | Reader value, hook & structure (partial summary pasted) | `CHANGES_REQUIRED` (paste full verbatim text + diff snippet) |
| Step 8 Round 1 (Attempt 2) | Gemini (`Auto`) | Full `article.md` (~2,154 words), Persona Card, Monday checklist | `VERDICT: APPROVED` |
| Step 8 Round 2 | Gemini (`Auto`) | Sentence length (`12–20` words), active voice, concrete-first flow | `VERDICT: APPROVED` (2 non-blocking sentence splits applied) |
| Step 8 Round 3 | Gemini (`Auto` + 3 PNGs) | `cst-patch-matrix.png`, `terminal-compare-patching.png`, `terminal-multiclient-fix.png`, CLI parity, compliance | `VERDICT: APPROVED` (1 non-blocking `/tmp/work/compare_patching.py` caption alignment applied) |
