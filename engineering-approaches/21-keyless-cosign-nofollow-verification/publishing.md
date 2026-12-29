# Publishing — Article #N02

## 1. Metadata

| Field | Value |
|:---|:---|
| Article ID | `#N02` *(Wave 2 · Candidate `#23 + #4`)* |
| Title | *Signing Data Feeds With Cosign—and Reading Bundles Without TOCTOU Races* |
| Slug | `21-keyless-cosign-nofollow-verification` |
| Subtitle | *Keyless Cosign attestation for raw data archives and SBOMs, paired with O_NOFOLLOW + fstat verification in Python.* |
| Subtitle length | **116 / 255** chars (verified) |
| Primary Platform | `Dev.to` |
| Dev.to Tags | `devsecops`, `python`, `security`, `showdev` *(4 lowercase alphanumeric tags)* |
| Cross-Post Order | `Dev.to` → `Substack` → `Medium` |
| Substack Tags (5) | `DevSecOps`, `Python`, `Supply Chain Security`, `Sigstore`, `Software Engineering` |
| Reddit Target (`1x`) | `r/devops` *(requires top personal affiliation disclaimer + self-contained narrative)* |
| Hacker News Title | `Keyless Cosign for data archives plus TOCTOU-safe bundle verification` *(69 / 80 chars)* |
| Repo Anchors | `JMartynov/mcp-fingerprints` + `JMartynov/mcp-vulnerabilities` |
| Status | `Ready` |

---

## 2. Image Alt Text

- `img/cosign-nofollow-flow.png` — *Two-stage architecture diagram showing GitHub Actions keyless Cosign signing of passports.json.gz and sbom.cdx.json on the left, and the five-stage O_NOFOLLOW + fstat + oneof structural validation + lazy sigstore Python verifier on the right.*
- `img/labrunner-base-fallback.png` — *Ubuntu 24.04 Lima VM terminal capture showing validate_sigstore_bundle passing pure-stdlib and verify_sigstore_bundle_crypto failing closed without [sigstore], while mcp-vuln verify-feed falls back deterministically to sha256-manifest.*
- `img/labrunner-toctou-crypto.png` — *Ubuntu 24.04 Lima VM terminal capture showing all four sections of demo_toctou_and_validation.py passing inside /tmp/venv with mcp-fingerprints[sigstore]==1.6.8 and sigstore==4.6.0.*

---

## 3. Platform Targets & Guardrails

- **Dev.to (Primary):** Title `<= 128` chars (`71` chars); 4 tags (`devsecops`, `python`, `security`, `showdev`); set canonical URL on Dev.to before cross-posting.
- **Substack:** Subtitle `<= 255` chars (`116` chars); convert Markdown pipe tables to PNGs or flat bullet lists; no `<a><code>...</code></a>`; no `text` fence tags.
- **Medium:** Convert via `scripts/publish/render_medium.py`; no Markdown pipe tables or nested lists.
- **Reddit (`r/devops`):** Strictly `1x` community post; include top personal affiliation disclaimer linking `JMartynov/mcp-fingerprints` and `JMartynov/mcp-vulnerabilities`; make the post self-contained (do not require clicking out to read the core walkthrough).
- **Hacker News:** Exact title `Keyless Cosign for data archives plus TOCTOU-safe bundle verification` (`69` chars `<= 80`).
- **Social (`LinkedIn / X`):**
  - LinkedIn (`<= 3,000` chars): Summarize raw archive signing (`passports.json.gz` + `sbom.cdx.json`) + `O_NOFOLLOW` / `fstat` verifier pattern.
  - X (`<= 280` chars, max 2 hashtags): *Sign raw archives in CI, then verify with O_NOFOLLOW + fstat before lazy crypto loads.* `#DevSecOps #SupplyChain` (`109` chars).

---

## 4. Pre-Publication Checklist

- [x] Subtitle verified at `116 / 255` chars; HN title verified at `69 / 80` chars; Dev.to tags verified (`4` lowercase alphanumeric tags).
- [x] Live code anchors, line semantics, workflows, and `2026-12-27` counts verified across both repos.
- [x] `img/cosign-nofollow-flow.svg` rendered to `img/cosign-nofollow-flow.png` and visually inspected.
- [x] Standalone `lab/` scripts tested locally with outputs captured in `lab/observed_outputs.md`.
- [x] **Stage 2A (`labrunner`):** Executed inside isolated zero-mount Lima VM `lab-n02` (`vm_type="vz"`, `mounts=[]`, `ephemeral=True`); verified `mcp-fingerprints==1.6.8` & `mcp-fingerprints[sigstore]==1.6.8` (`sigstore==4.6.0`) + `mcp-vulnerabilities==1.8.34` from PyPI, captured terminal SVG/PNGs, wrote `scenario_report.md`, and deleted `lab-n02`.
- [x] **Stage 2B (Authoring & Step 8 Gemini Review):** `article.md` drafted (`2,250` body words, Top Origin Note + Extended Bottom Invitation Footer), Step 4 (3 pre-draft rounds) and Step 8 Rounds 1, 2, and 3 (Attempt 2 with all 3 PNGs attached) all `VERDICT: APPROVED`.

---

## 5. Stage 2 `labrunner` Execution Plan

> **Completed (`2026-12-27`):** `mcp-fingerprints==1.6.8` and `mcp-vulnerabilities==1.8.34` verified directly from PyPI inside zero-mount Ubuntu `24.04.5 LTS` Lima VM `lab-n02` (cleaned up afterward). See [`scenario_report.md`](scenario_report.md).

> **Important Version Note:** Task 110 (`verify_sigstore_bundle_crypto`, `_read_regular_file_bytes`, `O_NOFOLLOW` + `fstat`, and `[sigstore]` optional extra) landed on `mcp-fingerprints` `main` (`24d83d14` / `pyproject.toml` `1.6.8`) ahead of PyPI `1.6.7`. Until `1.6.8` is released to PyPI, the Stage 2 `labrunner` setup **MUST** install `mcp-fingerprints` from `git+https://github.com/JMartynov/mcp-fingerprints.git@main` (and `.[sigstore]` in the full-crypto venv).

1. **Provision Scratch `labrunner`:** Clone `https://github.com/JMartynov/labrunner.git` into a temporary `/tmp` or scratch directory (never commit `labrunner` into `security_articles`).
2. **Zero-Mount Lima VM:** Create an ephemeral VM via `LimaSpec(vm_type="vz", mounts=[])`.
3. **Dual-Env Install Inside Guest:**
   - **Env A (Base — no `[sigstore]` extra):** `pip install "mcp-fingerprints @ git+https://github.com/JMartynov/mcp-fingerprints.git@main" mcp-vulnerabilities` -> verify `validate_sigstore_bundle` runs pure-stdlib, `verify_sigstore_bundle_crypto` fails closed with `"sigstore library is not installed; install mcp-fingerprints[sigstore]"`, and `mcp-vuln verify-feed` falls back cleanly to `"sha256-manifest"`.
   - **Env B (Full Crypto — with `[sigstore]` extra):** `pip install "mcp-fingerprints[sigstore] @ git+https://github.com/JMartynov/mcp-fingerprints.git@main" mcp-vulnerabilities` -> run `lab/demo_toctou_and_validation.py` and verify real `sigstore` import + `O_NOFOLLOW` symlink rejection + `oneof` structural validation + `verify_sigstore_bundle(..., require_sigstore=True)`.
   - Optionally verify a real released asset + `.sigstore.json` bundle from `JMartynov/mcp-vulnerabilities` GitHub Releases via `mcp-vuln verify-feed --offline` / online if network is enabled in the guest, or test `cosign` / `sigstore` fixture bundles.
4. **Capture Terminal Evidence:** Render terminal SVG/PNG screenshots into `img/` (showing exact CLI/Python commands on or right above the screenshot) and write `scenario_report.md`.
5. **Cleanup:** Run `limactl delete -f <vm_name>` and remove all temporary `labrunner` clones/scratch directories immediately after saving `scenario_report.md` and `img/` assets.

---

## 6. Step 8 Review Log

| Round | Reviewer | Focus | Outcome |
|:---:|:---|:---|:---|
| Step 4 (1–3) | Gemini (`Авто` / `pageId 12`) | Fact-check (`sigstore==4.6.0` `str` vs `dict`), `P4`/`P3` Persona Swap Test, style & readability blueprint | `LOCKED` (6 technical caveats & concrete Monday commands incorporated) |
| Step 8 R1 | Gemini (`Авто` / `pageId 13`) | Hook, Persona Fit (`P4`/`P3`), structure, Monday checklist | `VERDICT: APPROVED` (1 `NON-BLOCKING` YAML indentation fix applied) |
| Step 8 R2 | Gemini (`Авто` / `pageId 13`) | Sentence length (`12–20` words), active voice, scannability | `VERDICT: APPROVED` (2 `NON-BLOCKING` TL;DR/bio/Monday splits applied) |
| Step 8 R3 (Attempt 1) | Gemini (`Авто` / `pageId 13`) | Technical accuracy, `AGENT.md` §4–§6 compliance (text-only) | `VERDICT: CHANGES_REQUIRED` (`[APP_STEP_BACK -> Step 8_PNG_ATTACH]` for missing PNGs; `2` `NON-BLOCKING` clarifications applied) |
| Step 8 R3 (Attempt 2) | Gemini (`Авто` / `pageId 13` + 3 PNGs) | Full visual inspection (`cosign-nofollow-flow.png`, `labrunner-base-fallback.png`, `labrunner-toctou-crypto.png`) + technical/compliance check | `VERDICT: APPROVED` |
