# Scenario Report — Article #N02

**Status:** `Verified` — executed inside an isolated zero-mount Lima VM (`lab-n02`, `mounts: []`, `ephemeral: True`) via `labrunner` on `2026-12-27`.

---

## 1. Isolated Guest Environment (`labrunner` / Lima)

| Component | Observed Value |
|:---|:---|
| VM Spec | `LimaSpec(name="lab-n02", arch="aarch64", vm_type="vz", mounts=[], ephemeral=True)` |
| Guest OS & Kernel | `Ubuntu 24.04.5 LTS` (`Linux 6.8.0-147-generic aarch64`) |
| Guest Python | `Python 3.12.3` inside `/tmp/venv` |
| Installed Packages (Base) | `mcp-fingerprints==1.6.8` (PyPI, Task 110 verified present), `mcp-vulnerabilities==1.8.34` (PyPI) |
| Installed Packages (`[sigstore]`) | `mcp-fingerprints[sigstore]==1.6.8` + `sigstore==4.6.0` (PyPI) |
| Local Repo Unit Tests (`2026-12-27`) | `mcp-fingerprints/tests/test_sbom_exporter.py` (`31 passed in 0.14s`); `mcp-vulnerabilities/tests/test_attestation_verifier.py` (`2 passed in 0.30s`) |

> **PyPI Verification Note:** Probing `'mcp-fingerprints==1.6.8'` from PyPI inside the zero-mount VM succeeded (`returncode=0`) and confirmed `verify_sigstore_bundle_crypto` is live in `1.6.8` on PyPI.

---

## 2. Commands Executed Inside `/tmp/venv`

```bash
# 1. Provision isolated venv without [sigstore] extra
python3 -m venv /tmp/venv
/tmp/venv/bin/pip install --upgrade pip
/tmp/venv/bin/pip install --no-input 'mcp-fingerprints==1.6.8' mcp-vulnerabilities

# 2. Base-install checks (no sigstore installed)
/tmp/venv/bin/python -c 'from mcp_fingerprints.sbom_exporter import validate_sigstore_bundle, verify_sigstore_bundle_crypto; ...'
/tmp/venv/bin/mcp-vuln verify-feed --feed /tmp/work/feed_test/vulnerabilities.json.gz --manifest /tmp/work/feed_test/manifest.json --bundle /tmp/work/feed_test/vulnerabilities.json.gz.sigstore.json --json
/tmp/venv/bin/python /tmp/work/demo_toctou_and_validation.py

# 3. Install [sigstore] extra (sigstore==4.6.0) and re-verify
/tmp/venv/bin/pip install --no-input 'mcp-fingerprints[sigstore]==1.6.8'
/tmp/venv/bin/python /tmp/work/demo_toctou_and_validation.py
/tmp/venv/bin/mcp-vuln verify-feed --feed /tmp/work/feed_test/vulnerabilities.json.gz --manifest /tmp/work/feed_test/manifest.json --bundle /tmp/work/feed_test/vulnerabilities.json.gz.sigstore.json --offline
```

---

## 3. Observed Outputs & Metrics

| Check | Environment | Observed Result |
|:---|:---|:---|
| `validate_sigstore_bundle(bundle)` | Base (no `sigstore`) | `True []` (pure-stdlib passes without `[sigstore]`) |
| `verify_sigstore_bundle_crypto(...)` | Base (no `sigstore`) | `False ['sigstore library is not installed; install mcp-fingerprints[sigstore]']` (fail closed) |
| `mcp-vuln verify-feed --json` | Base (no `sigstore`) | `verified: true`, `method: "sha256-manifest"`, `sha256: "76071597..."` (deterministic fallback) |
| `demo_toctou_and_validation.py` | Base (no `sigstore`) | `ALL LAB ASSERTIONS PASSED in 0.0280s` |
| `demo_toctou_and_validation.py` | Full (`sigstore==4.6.0`) | `ALL LAB ASSERTIONS PASSED in 0.0283s` (`Errno 40` `ELOOP` on Ubuntu Linux `O_NOFOLLOW`) |
| `verify_sigstore_bundle_crypto(...)` on dummy bundle | Full (`sigstore==4.6.0`) | `ok=False`, parses raw `bundle_raw` str cleanly into `sigstore` Pydantic `Bundle` and fails closed on missing `tlogEntries` |
| `mcp-vuln verify-feed --offline` on dummy bundle | Full (`sigstore==4.6.0`) | Exit code `2`: `Bundle.from_json()` fails with `json_type` because `verifier.py` passes a parsed `dict` instead of `str` |
| `mcp-vuln verify-feed` on tampered feed | Full (`sigstore==4.6.0`) | Exit code `1`: `Checksum mismatch error: Hash mismatch for vulnerabilities.json.gz` |

### Verbatim `labrunner` PTY Output (`lab/demo_toctou_and_validation.py` inside `lab-n02`)

```text
$ /tmp/venv/bin/python /tmp/work/demo_toctou_and_validation.py
=== [1/4] Symlink & Post-lstat TOCTOU Trap (O_NOFOLLOW + fstat) ===
Naive exists()+open() on symlink -> exists=True, read='DUMMY_SECRET=do_not_read_via_symlink'
Hardened symlink bundle rejected -> ok=False, errors=['sigstore bundle path must not be a symlink: /tmp/n02_cosign_lab_9f894sme/evil_bundle.sigstore.json']
Hardened directory rejected      -> ok=False, errors=['sigstore bundle path must be a regular file: /tmp/n02_cosign_lab_9f894sme/dir_bundle']
Post-lstat race caught by O_NOFOLLOW -> data=None, err=failed to read sigstore bundle file: [Errno 40] Too many levels of symbolic links: '/tmp/n02_cosign_lab_9f894sme/evil_bundle.sigstore.json'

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

ALL LAB ASSERTIONS PASSED in 0.0283s
```

---

## 4. Visual & Terminal Assets (`img/`)

- `img/cosign-nofollow-flow.svg` + `img/cosign-nofollow-flow.png` — Two-stage architecture diagram (CI release signing + five-stage `O_NOFOLLOW`/`fstat` verifier).
- `img/labrunner-base-fallback.svg` + `img/labrunner-base-fallback.png` — Zero-mount `lab-n02` capture comparing base `verify_sigstore_bundle_crypto` fail-closed behavior against `mcp-vuln verify-feed` `sha256-manifest` fallback when `sigstore` is absent.
- `img/labrunner-toctou-crypto.svg` + `img/labrunner-toctou-crypto.png` — Zero-mount `lab-n02` capture of `demo_toctou_and_validation.py` passing all 4 stages inside `/tmp/venv` with `mcp-fingerprints[sigstore]==1.6.8` (`sigstore==4.6.0`).
