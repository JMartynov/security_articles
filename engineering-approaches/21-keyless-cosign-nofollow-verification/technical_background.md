# Technical Background — Article #N02

**Verified:** `as of 2026-12-27` against live checkouts of `JMartynov/mcp-fingerprints` (`ea364da0`, including Task 110 commit `24d83d14` and validator hardening `78461360`) and `JMartynov/mcp-vulnerabilities` (`7fee1672`).  
**Scope:** Verified paths, symbols, workflows, test counts, and design contrasts for keyless Cosign release signing and TOCTOU-safe Sigstore bundle verification.

---

## 1. Live Repository Snapshot (`2026-12-27`)

| Metric / Anchor | `JMartynov/mcp-fingerprints` | `JMartynov/mcp-vulnerabilities` |
|:---|:---|:---|
| Local `HEAD` commit | `ea364da0` *(Task 110 in `24d83d14`)* | `7fee1672` |
| `pyproject.toml` version | `1.6.8` *(PyPI release at `1.6.7`; Task 110 is on `main`)* | `1.8.33` |
| Catalog count (`2026-12-27`) | `6,784` passports (`data/fingerprints/**/*.json`) | `1,046` advisories (`data/vulnerabilities/**/*.json`) |
| Sigstore dependency packaging | `[project.optional-dependencies].sigstore = ["sigstore>=4.0.0"]` | `[project.optional-dependencies].dev = [..., "sigstore>=3.0.0", ...]` |
| Release signing workflow | `.github/workflows/release.yml` (`cosign-release: "v3.0.2"`) | `.github/workflows/sign_release.yml` (`gh-action-sigstore-python@v3.0.0`) |
| Verifier implementation | `src/mcp_fingerprints/sbom_exporter.py` | `src/mcp_vulnerabilities/attestation/verifier.py` |
| Relevant test suites (`2026-12-27`) | `tests/test_sbom_exporter.py`: `31 passed in 0.14s` | `tests/test_attestation_verifier.py`: `2 passed in 0.30s`; `tests/test_differential_probe_and_sigstore.py`: `6 passed in 1.19s` |

---

## 2. Release Signing Workflows

### 2.1 `mcp-fingerprints/.github/workflows/release.yml` (Task 110, `24d83d14`)

- **Permissions:** `id-token: write`, `contents: write` on the `publish` and `notify-downstream` jobs.
- **Cosign installation:** `sigstore/cosign-installer@v4.1.4` pinned to `cosign-release: "v3.0.2"`.
- **Failure handling:** Uses `set -euo pipefail` and removed the legacy best-effort `|| true` suffix so signing failures fail the release upload step rather than silently publishing unsigned artifacts.
- **Signed assets produced on `github.event_name == 'release'`:**
  1. `mcp-fingerprints export-sbom --all --format cyclonedx --output sbom.cdx.json`
  2. `cosign sign-blob --yes --bundle sbom.cdx.json.sigstore.json sbom.cdx.json`
  3. `sha256sum passports.json.gz > SHA256SUMS.txt`
  4. `cosign sign-blob --yes --bundle passports.json.gz.sigstore.json passports.json.gz`
  5. `gh release upload "${TAG_NAME}" "${ASSETS[@]}" --clobber` uploading `passports.json.gz`, `SHA256SUMS.txt`, `passports.json.gz.sigstore.json`, `sbom.cdx.json`, `sbom.cdx.json.sigstore.json`, plus optional `RELEASE_DELTA.md` (`web/updates/${TAG_NAME}.md`).

### 2.2 `mcp-vulnerabilities/.github/workflows/sign_release.yml`

- **Permissions:** `id-token: write`, `contents: write`, `packages: write`.
- **Signing action:** Uses `sigstore/gh-action-sigstore-python@v3.0.0` (instead of the Go `cosign` binary) across `dist/*.whl`, `dist/*.tar.gz`, `dist/provenance.txt`, `docs/data/vulnerabilities.json.gz`, `docs/data/mcp_catalog_index.json`, and `docs/data/manifest.json`.
- **Upload:** Uploads `dist/*.sigstore.json` and `docs/data/*.sigstore.json` via `gh release upload "$TAG_NAME" "${BUNDLES[@]}" --clobber`.

---

## 3. Verification Architecture in `mcp-fingerprints/src/mcp_fingerprints/sbom_exporter.py`

### 3.1 Detached Attestation Metadata (`build_sigstore_attestation_metadata`, lines 24–50)

- Pure-stdlib helper matching `mcp_fingerprints.lockfile` field conventions (`sigstore_bundle`, `sigstore_identity`, `sigstore_issuer`).
- Accepts either an SBOM `dict` (hashed deterministically via `canonicalize_json(sbom_or_digest)` + SHA-256) or a non-empty digest `str`; raises `ValueError` on blank strings.

### 3.2 Structural Pre-Validation (`validate_sigstore_bundle`, lines 53–110)

- Pure-stdlib validator accepting `dict | str | Path` and returning `(ok: bool, errors: list[str])`.
- Handles `OSError`, `UnicodeDecodeError`, and `json.JSONDecodeError` cleanly (`78461360` added `UnicodeDecodeError` + `oneof` checks).
- Enforces:
  1. Root must be a JSON object (`dict`).
  2. `mediaType` must be a string starting with `SIGSTORE_BUNDLE_MEDIA_TYPE_PREFIX` (`"application/vnd.dev.sigstore.bundle"`).
  3. `verificationMaterial` must be a non-empty `dict`.
  4. **Strict `oneof` payload check:** must include either `"dsseEnvelope"` OR `"messageSignature"`, never both and never neither, and the chosen key must be a non-empty `dict`.

### 3.3 TOCTOU-Safe Descriptor-Bound File Reading (`_inspect_regular_file`, lines 113–125; `_read_regular_file_bytes`, lines 128–149)

- `_inspect_regular_file(path: Path, label: str) -> str | None`:
  - Calls `path.lstat()` (does not follow symlinks).
  - Rejects `FileNotFoundError`, `OSError`, `stat.S_ISLNK(st.st_mode)` (`"<label> path must not be a symlink: ..."`), and non-regular files via `not stat.S_ISREG(st.st_mode)` (`"<label> path must be a regular file: ..."`).
- `_read_regular_file_bytes(path: Path, label: str) -> tuple[bytes | None, str | None]`:
  - Calls `_inspect_regular_file(path, label)` first for clear diagnostics.
  - Opens atomically with `flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0)` via `os.open(path, flags)`. If a symlink was swapped into `path` after `lstat()`, POSIX kernels fail `os.open` with `ELOOP` (`OSError`).
  - Immediately inspects the opened file descriptor with `os.fstat(fd)` and verifies `stat.S_ISREG(fst.st_mode)` (catching race swaps to FIFOs, sockets, or device nodes before reading).
  - Transfers ownership to `os.fdopen(fd, "rb")` (`fd = -1`), reads bytes once, and guarantees descriptor closure in `finally` if an exception occurs before `fdopen`.

### 3.4 Lazy Optional Extra Loading (`_load_sigstore`, lines 152–175)

- Keeps base `mcp-fingerprints` installs lightweight (`packaging`, `pyyaml`, `tenacity` only).
- Distinguishes two failure classes:
  - `ModuleNotFoundError` on `import sigstore` -> `"sigstore library is not installed; install mcp-fingerprints[sigstore]"`
  - `ImportError` on `import sigstore` or missing `sigstore.models.Bundle`, `sigstore.verify.Verifier`, `sigstore.verify.policy.Identity` -> `"installed sigstore version is incompatible: ...; install mcp-fingerprints[sigstore]"`

### 3.5 End-to-End Fail-Closed Verifier (`verify_sigstore_bundle_crypto`, lines 178–260)

1. Reads `bundle_path` **once** via `_read_regular_file_bytes(bundle_file, "sigstore bundle")` and decodes UTF-8 (`UnicodeDecodeError` -> fail closed).
2. Validates that exact `bundle_raw` string structurally with `validate_sigstore_bundle(bundle_raw)` before loading `sigstore`.
3. Checks `artifact` via `_inspect_regular_file(artifact, "artifact")` and validates that `expected_identity` and `expected_oidc_issuer` are non-empty after `.strip()` (`expected_identity` is an exact SAN string match, not a regex).
4. Lazy-loads `(Verifier, Bundle, Identity)` via `_load_sigstore()`; fails closed if absent or incompatible.
5. Reads `artifact` **once** via `_read_regular_file_bytes(artifact, "artifact")` (`O_NOFOLLOW` + `fstat`).
6. Parses `Bundle.from_json(bundle_raw)` (same in-memory string validated in step 2), constructs `Identity(identity=identity_clean, issuer=issuer_clean)`, invokes `Verifier.production(offline=offline).verify_artifact(input_=artifact_bytes, bundle=bundle, policy=policy)`, and catches any exception into `(False, [f"sigstore verification failed: {exc}"])`.

---

## 4. Contrast With `mcp-vulnerabilities` (`verifier.py` & `verify-feed`)

- **`src/mcp_vulnerabilities/attestation/verifier.py` (`verify_sigstore_bundle`):**
  - Uses `_load_sigstore()` checking `sys.modules[mod] is None` for test monkeypatching, returning `None` for both missing and incompatible installs.
  - Reads `bundle_path` with `open(bundle_path, "r")` and `target_path` with `open(target_path, "rb")` without `O_NOFOLLOW` + `fstat` guards and without `oneof` pre-validation.
  - Supports `require_sigstore: bool = False`:
    - When `require_sigstore=False` and `sigstore` is unavailable, deterministically falls back to `"sha256-manifest"` verification against `hash_file(target_path)` and sibling `manifest.json`.
    - When `require_sigstore=True`, fails closed (`verified=False, method="sigstore-required"`).
- **`src/mcp_vulnerabilities/cli/handlers/catalog.py` (`handle_verify_feed` -> `mcp-vuln verify-feed`):**
  - Accepts `--feed`, `--manifest`, `--bundle`, `--expected-identity`, `--expected-issuer`, `--offline`, `--json`.
  - Exit codes: `0` success, `1` manifest checksum mismatch (`ChecksumMismatchError`), `2` signature verification failure, `3` missing feed/bundle or manifest error.
  - Calls `verify_sigstore_bundle(...)` without `require_sigstore=True`, preserving CLI fallback to `sha256-manifest` when the optional `sigstore` dependency is omitted.
