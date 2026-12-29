# Observed Outputs — Article #N02 (Stage 1 Local Verification)

- **Observed Date:** `2026-12-27`
- **Host Environment:** macOS (local pre-Lima verification against `mcp-fingerprints` `ea364da0` / Task 110 `24d83d14` and `mcp-vulnerabilities` `7fee1672`)
- **Stage 2 Note:** Isolated zero-mount Lima `labrunner` verification (installing `git+https://github.com/JMartynov/mcp-fingerprints.git@main` with and without `[sigstore]`) will populate `scenario_report.md`.

---

## 1. Standalone Lab (`bash lab/run_lab.sh`)

```text
=== [1/4] Symlink & Post-lstat TOCTOU Trap (O_NOFOLLOW + fstat) ===
Naive exists()+open() on symlink -> exists=True, read='DUMMY_SECRET=do_not_read_via_symlink'
Hardened symlink bundle rejected -> ok=False, errors=['sigstore bundle path must not be a symlink: /var/folders/rj/7lkt23kx4mv0xsfmv49rf3j00000gp/T/n02_cosign_lab_v5isg35p/evil_bundle.sigstore.json']
Hardened directory rejected      -> ok=False, errors=['sigstore bundle path must not be a regular file: /var/folders/rj/7lkt23kx4mv0xsfmv49rf3j00000gp/T/n02_cosign_lab_v5isg35p/dir_bundle']
Post-lstat race caught by O_NOFOLLOW -> data=None, err=failed to read sigstore bundle file: [Errno 62] Too many levels of symbolic links: '/var/folders/rj/7lkt23kx4mv0xsfmv49rf3j00000gp/T/n02_cosign_lab_v5isg35p/evil_bundle.sigstore.json'

=== [2/4] Pure-Stdlib validate_sigstore_bundle() & oneof Enforcement ===
  valid_dsse                   -> ok=True  errors=[]
  valid_msg                    -> ok=True  errors=[]
  dual_oneof_violation         -> ok=False errors=["bundle must not include both 'dsseEnvelope' and 'messageSignature'"]
  wrong_mediatype              -> ok=False errors=["mediaType must be a string starting with 'application/vnd.dev.sigstore.bundle'"]
  empty_verificationMaterial   -> ok=False errors=['verificationMaterial must be a non-empty object']
  invalid_utf8_bytes           -> ok=False errors=["failed to read sigstore bundle file: 'utf-8' codec can't decode byte 0xff in position 0: invalid start byte"]
  attestation metadata sha256  -> 20b5397e8c658dd61fca0ec2ea9a3841f979716daace2ab4ff747648d9bf9d18

=== [3/4] Lazy [sigstore] Loading & Fail-Closed SAN/Issuer Policy ===
Missing sigstore extra     -> ok=False, errors=['sigstore library is not installed; install mcp-fingerprints[sigstore]']
Incompatible sigstore pkg  -> ok=False, errors=['installed sigstore version is incompatible: import of sigstore.models halted; None in sys.modules; install mcp-fingerprints[sigstore]']
Blank identity/issuer      -> ok=False, errors=['expected_identity must be a non-empty string', 'expected_oidc_issuer must be a non-empty string']
Valid mocked crypto verify -> ok=True, offline=True, trimmed_id=https://github.com/JMartynov/mcp-fingerprints/.github/workflows/release.yml@refs/tags/v1.6.8

=== [4/4] Cross-Repo Comparison: mcp-vulnerabilities verify_sigstore_bundle ===
require_sigstore=False -> verified=True, method=sha256-manifest, reason=SHA-256 digest matches manifest
require_sigstore=True  -> verified=False, method=sigstore-required, reason=Sigstore library unavailable while require_sigstore=True

ALL LAB ASSERTIONS PASSED in 0.0450s
```

## 2. Live Repository Unit Tests (`2026-12-27`)

- `mcp-fingerprints` (`.venv/bin/pytest tests/test_sbom_exporter.py -q`):
  - `31 passed in 0.14s`
- `mcp-vulnerabilities` (`.venv/bin/pytest tests/test_attestation_verifier.py -q`):
  - `2 passed in 0.30s`
- `mcp-vulnerabilities` (`.venv/bin/pytest tests/test_differential_probe_and_sigstore.py -q`):
  - `6 passed in 1.19s`
