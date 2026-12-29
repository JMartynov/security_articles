# Plan — Article #N02: Signing Data Feeds With Cosign—and Reading Bundles Without TOCTOU Races

- **Article ID:** `#N02` *(Wave 2 · Candidate `#23 + #4`)*
- **Track & Directory:** `engineering-approaches/21-keyless-cosign-nofollow-verification/`
- **Target Audience:** `P4: DevSecOps / CI-CD Pipeline Architect` *(Secondary: `P3: Application Security (AppSec) Engineer`)*
- **Target Length:** `~2,000 words`
- **Target Platforms:** `Dev.to` (Primary: `#devsecops`, `#python`, `#security`, `#showdev`) → `Substack` → `Medium` · Reddit (`1x`): `r/devops` *(top personal affiliation disclaimer + self-contained)* · Hacker News (`<= 80` chars): `Keyless Cosign for data archives plus TOCTOU-safe bundle verification` (`69` chars) · `LinkedIn / X`
- **Source Anchors:**
  - `JMartynov/mcp-fingerprints`: `src/mcp_fingerprints/sbom_exporter.py` (Task 110: `build_sigstore_attestation_metadata`, `validate_sigstore_bundle`, `_inspect_regular_file`, `_read_regular_file_bytes`, `_load_sigstore`, `verify_sigstore_bundle_crypto`), `.github/workflows/release.yml` (`cosign-release: "v3.0.2"`), `tests/test_sbom_exporter.py`, `pyproject.toml`
  - `JMartynov/mcp-vulnerabilities`: `src/mcp_vulnerabilities/attestation/verifier.py` (`verify_sigstore_bundle`, `_load_sigstore`), `src/mcp_vulnerabilities/cli/handlers/catalog.py` (`handle_verify_feed`), `.github/workflows/sign_release.yml`

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P4: DevSecOps / CI-CD Pipeline Architect` *(Secondary: `P3: Application Security (AppSec) Engineer`)*
- **Kind of People & Stack:** Platform and CI/CD engineers maintaining GitHub Actions release pipelines (`id-token: write`, `sigstore/cosign-installer`), CycloneDX SBOM exports, gzipped catalog feeds (`passports.json.gz`, `vulnerabilities.json.gz`), and Python CLI verifiers in downstream builds.
- **Working Scenario:** Consider a DevSecOps team that already signs OCI container images with keyless Cosign, while their nightly security data archives and CycloneDX SBOMs ship with a plain `SHA256SUMS.txt` or a best-effort `cosign sign-blob ... || true` step. Even after adding `.sigstore.json` bundles, their Python consumer calls `Path.exists()`, validates JSON, and opens the files in separate steps—leaving a symlink/TOCTOU window and pulling `sigstore` into every minimal runtime image.
- **Active Task / Goal:** Ship tamper-evident keyless Sigstore bundles for raw data archives and SBOMs in GitHub Actions without `|| true` failure masking, and verify those bundles in Python without TOCTOU races or mandatory heavy crypto dependencies in base installs.
- **Current Workflow & Day-to-Day Progress:** Teams either stop at `SHA256SUMS.txt` (no CI OIDC provenance) or add a naive `open()`-based `sigstore` check that re-reads files across validation and verification and breaks slim CLI environments where `[sigstore]` is not installed.
- **Pain Points & Core Blind Spot:** Container signing tutorials ignore raw data feeds, `|| true` silently ships unsigned artifacts when OIDC fails, and multi-open file readers violate descriptor binding between structural validation and cryptographic verification.
- **How This Article Resolves It:** Pair strict `set -euo pipefail` + pinned `cosign sign-blob --yes --bundle` in GitHub Actions with a five-stage Python verifier (`_read_regular_file_bytes` via `O_NOFOLLOW` + `fstat`, pure-stdlib `validate_sigstore_bundle` `oneof` pre-checks, trimmed SAN/issuer checks, lazy `_load_sigstore` optional extra, and single-read artifact verification).
- **Concrete Before → After:**
  - **Before:** Release feeds ship unsigned or silently drop Cosign errors via `|| true`; local verifiers re-read mutable paths across `exists()` / `validate()` / `verify()`, or force `sigstore` onto every slim install.
  - **After:** Every release uploads `passports.json.gz`, `sbom.cdx.json`, and their `.sigstore.json` bundles atomically; Python consumers verify exact open descriptors with fail-closed `O_NOFOLLOW` + `fstat` and lazy `[sigstore]` loading.

---

## 1. Core Idea & Value for Readers

Keyless OIDC signing is just as useful for gzipped JSON feeds and CycloneDX SBOMs as it is for container images—provided CI never swallows signing errors and the verifier reads both bundle and artifact safely. Reading once with `O_NOFOLLOW` + `fstat`, enforcing pure-stdlib structural `oneof` checks before touching crypto libraries, and lazy-loading `[sigstore]` is a transferable pattern for any Python CLI verifying signed release blobs.

## 2. Opening Hook (2-Sentence Hook + Framing Check)

> "A release pipeline can run keyless Cosign on its Docker images while quietly shipping its nightly `passports.json.gz` feed and CycloneDX SBOM with a `SHA256SUMS.txt` file—or a signing step masked by `|| true`. Even when teams add `.sigstore.json` bundles, a naive Python verifier that stats, parses, and verifies a file path in separate steps can still be tricked by a symlink swap before cryptography ever runs."

- **Framing Check:** Third-person hypothetical framing anchored directly in `P4`'s GitHub Actions release workflow and Python CLI consumer; zero fabricated first-person anecdotes.

## 3. Section-by-Section Outline

1. **The blind spot in "we already run Cosign"** — why raw data feeds (`passports.json.gz`, `sbom.cdx.json`, `vulnerabilities.json.gz`) get left behind on `SHA256SUMS.txt` or `|| true` in `release.yml`, and what keyless OIDC provenance proves that checksums cannot.
2. **Signing raw archives and SBOMs cleanly in GitHub Actions** — walking through `.github/workflows/release.yml` (`id-token: write`, `sigstore/cosign-installer@v4.1.4` pinned to `cosign-release: "v3.0.2"`, `set -euo pipefail`, `export-sbom`, `cosign sign-blob --yes --bundle`), contrasted with `sign_release.yml` (`sigstore/gh-action-sigstore-python@v3.0.0`).
3. **Why naive Python bundle verifiers leak trust at the filesystem boundary** — showing the three gaps in a typical `Path.exists()` -> `json.load()` -> `open()` verifier: symlink traversal, TOCTOU swaps between structural checks and crypto parsing, and unguarded `oneof` / malformed bundle inputs reaching third-party parsers.
4. **The five-stage `O_NOFOLLOW` + `fstat` + lazy-crypto pipeline** — deep dive into `src/mcp_fingerprints/sbom_exporter.py` (Task 110): `_inspect_regular_file`, `_read_regular_file_bytes` (`O_RDONLY | O_NOFOLLOW` + `fstat(fd)` + `S_ISREG`), single-read `bundle_raw` reuse across `validate_sigstore_bundle` (`dsseEnvelope` XOR `messageSignature`) and `Bundle.from_json`, trimmed SAN/issuer checks, and `_load_sigstore` distinguishing missing vs. incompatible installs.
5. **Strict fail-closed vs. manifest fallback (an honest cross-repo comparison)** — comparing `mcp-fingerprints`'s `verify_sigstore_bundle_crypto` against `mcp-vulnerabilities`'s `verify_sigstore_bundle` (`require_sigstore=True` vs. `sha256-manifest` fallback in `verify-feed`), and explaining when each trade-off fits.
6. **What to do on Monday** — 3-step `P4` rollout: (1) drop `|| true` and pin `cosign-release` in CI, (2) wrap bundle/artifact reads in `O_NOFOLLOW` + `fstat` + `oneof` pre-validation, (3) gate strict production consumers with `[sigstore]` optional extras and offline unit tests.

## 4. Honest Limitations

- **OIDC online trust roots:** When `offline=False` (the default in `verify_sigstore_bundle_crypto`), `Verifier.production(offline=False)` may refresh TUF metadata over the network; air-gapped runners require pre-provisioned TUF trust roots or explicit offline verification workflows.
- **Leaf-component `O_NOFOLLOW` scope & OS differences:** `os.O_NOFOLLOW` rejects a symlink at the final path segment, not symlinked parent directories (which require directory-fd `openat` traversal if untrusted parent paths are possible), and Windows lacks `O_NOFOLLOW` (`getattr(os, "O_NOFOLLOW", 0)`).
- **Exact SAN matching:** `verify_sigstore_bundle_crypto` matches `expected_identity` as an exact SAN string rather than a regex/glob, so tag-based workflow identities (`...@refs/tags/v1.6.8`) must match the verified release ref.
- **Parity gap in `mcp-vulnerabilities`:** As of `2026-12-27`, `mcp-vulnerabilities/src/mcp_vulnerabilities/attestation/verifier.py` (`verify_sigstore_bundle`) still uses standard `open()` without `O_NOFOLLOW`/`fstat` or `validate_sigstore_bundle` `oneof` pre-checks, and the `mcp-vuln verify-feed` CLI defaults to `require_sigstore=False` (falling back to `sha256-manifest` when `sigstore` is absent).

## 5. Multi-Platform Formatting Pre-Check

- **Dev.to (Primary):** Title `<= 128` chars; exact 4 lowercase tags: `devsecops`, `python`, `security`, `showdev`; standard GFM tables and fenced code blocks supported.
- **Substack:** Subtitle `<= 255` chars; convert any pipe tables to PNGs or flat lists; no `<a><code>...</code></a>` links; no `text` code-fence language tags.
- **Medium:** No Markdown pipe tables, no nested lists; render via `scripts/publish/render_medium.py`.
- **Reddit (`r/devops`, `1x` only):** Self-contained post with explicit top personal affiliation disclaimer (`JMartynov/mcp-fingerprints` & `JMartynov/mcp-vulnerabilities`).
- **Hacker News:** Exact title `Keyless Cosign for data archives plus TOCTOU-safe bundle verification` (`69` chars `<= 80`).
- **Social (`LinkedIn / X`):** LinkedIn `<= 3,000` chars; X `<= 280` chars, max 2 hashtags (`#DevSecOps #SupplyChain`).

## 6. GitHub Repositories & Standards to Reference

- **Source / Promoted Repos (`<= 3` mentions each):** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints) · [`JMartynov/mcp-vulnerabilities`](https://github.com/JMartynov/mcp-vulnerabilities)
- **External References / Standards:** Sigstore Bundle specification (`application/vnd.dev.sigstore.bundle`), `sigstore/cosign-installer` (`v4.1.4` / `cosign` `v3.0.2`), `sigstore/gh-action-sigstore-python` (`v3.0.0`), `sigstore-python` (`>=4.0.0`), CycloneDX 1.6, POSIX `O_NOFOLLOW` / `fstat(2)` semantics.

## 7. Local Files in This Article Folder

- `plan.md` — This editorial plan.
- `comparison.md` — Verified comparison of signing and bundle-verification approaches.
- `technical_background.md` — Verified dossier of live code, workflows, tests, and `2026-12-27` counts.
- `publishing.md` — Platform metadata, pre-publication checklist, and Stage 2 `labrunner` plan.
- `lab/` — Standalone reproducible scripts and `observed_outputs.md`.
- `img/` — Architecture diagram (`cosign-nofollow-flow.{svg,png}`) and Stage 2 terminal captures.
