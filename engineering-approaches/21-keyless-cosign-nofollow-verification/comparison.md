# Competitive & Architectural Comparison — Article #N02

**Topic:** Signing raw data archives/SBOMs with keyless Cosign and reading `.sigstore.json` bundles safely in Python without TOCTOU races.  
**Verification Basis:** Live inspection of `JMartynov/mcp-fingerprints` (`ea364da0` / Task 110 `24d83d14`), `JMartynov/mcp-vulnerabilities` (`7fee1672`), Sigstore Cosign (`v3.0.2`), and `sigstore-python` (`>=4.0.0`) as of `2026-12-27`.  
**Legend:** `Yes` = built-in/verified · `Partial` = conditional or limited · `No` = absent

---

## 1. Signing Raw Data Feeds & SBOMs in CI/CD

**Story:** `SHA256SUMS.txt` proves bytes didn't flip in transit, not who built them; long-lived GPG keys shift the risk to CI secret rotation; keyless Cosign binds ephemeral OIDC identity to raw `.json.gz` and `.cdx.json` blobs.

| Capability | Keyless Cosign (`cosign sign-blob`) | `gh-action-sigstore-python` (`v3.0.0`) | GPG Detached Keys (`.asc`) | Raw `SHA256SUMS.txt` / `manifest.json` |
|---|:---:|:---:|:---:|:---:|
| Works on raw `.json.gz` & `.cdx.json` feeds | Yes | Yes | Yes | Yes |
| Zero long-lived signing secrets in CI | Yes (OIDC `id-token: write`) | Yes (OIDC `id-token: write`) | No (private key + passphrase secret) | Yes (unsigned) |
| Public transparency log proof (Rekor) | Yes | Yes | No (optional manual) | No |
| Cryptographic workflow/ref identity binding | Yes (Fulcio cert SAN + OIDC issuer) | Yes (Fulcio cert SAN + OIDC issuer) | Partial (key fingerprint only) | No |
| Emits standard `.sigstore.json` bundle | Yes (`--bundle`) | Yes (`*.sigstore.json`) | No | No |
| Fails build when signing breaks | Yes (with `set -euo pipefail`, no `\|\| true`) | Yes | Depends on script | N/A |

**Honest takeaways:**
- `cosign sign-blob` and `gh-action-sigstore-python` produce compatible Sigstore bundles; `mcp-fingerprints` uses `cosign-installer@v4.1.4` (`cosign-release: "v3.0.2"`) in `release.yml`, whereas `mcp-vulnerabilities` uses `sigstore/gh-action-sigstore-python@v3.0.0` in `sign_release.yml`.
- Neither removes the need for `SHA256SUMS.txt` or `manifest.json` if downstream tools only check hashes—shipping both gives legacy consumers checksums and security consumers OIDC provenance.

---

## 2. Python Bundle Verification Strategies

**Story:** Cryptographic verification is only as trustworthy as the file-reading and policy checks around it.

| Verification Check | `mcp-fingerprints` (`verify_sigstore_bundle_crypto`) | `mcp-vulnerabilities` (`verify_sigstore_bundle`) | Naive `Path.exists()` + `open()` + `sigstore` |
|---|:---:|:---:|:---:|
| Rejects symlinks & non-regular files (`lstat` + `O_NOFOLLOW` + `fstat`) | Yes (bundle & artifact) | No (uses standard `open()`) | No |
| Single-read bundle reuse (structural check -> crypto parse) | Yes (`bundle_raw` reused) | No | Rarely |
| Pure-stdlib `oneof` (`dsseEnvelope` XOR `messageSignature`) pre-check | Yes (`validate_sigstore_bundle`) | No | No |
| Optional `[sigstore]` extra (lightweight base install) | Yes (`_load_sigstore` lazy load) | Yes (`_load_sigstore` lazy load) | Often hard dependency |
| Distinguishes missing vs. incompatible `sigstore` install | Yes (`ModuleNotFoundError` vs `ImportError`) | No (returns `None` for both) | No |
| Fails closed when `sigstore` is missing | Yes (always returns `(False, errors)`) | Partial (only if `require_sigstore=True`; `verify-feed` defaults to `False`) | Crashes (`ImportError`) or skips |
| Rejects empty/whitespace OIDC identity & issuer | Yes (strips & checks non-empty) | Partial (defaults to hardcoded workflow/issuer) | Caller-dependent |
| Fallback to SHA-256 manifest when `sigstore` absent | No (strict crypto only) | Yes (when `require_sigstore=False`) | No |

**Honest takeaways:**
- `mcp-fingerprints`'s `verify_sigstore_bundle_crypto` is strictly hardened for bundle/artifact file safety and fail-closed verification, making it the reference pattern for the article.
- `mcp-vulnerabilities`'s `verify_sigstore_bundle` intentionally supports a `"sha256-manifest"` fallback for zero-extra CLI users running `mcp-vuln verify-feed`, while exposing `require_sigstore=True` for strict programmatic callers (such as `NetworkMCPScanner.probe_endpoint()`). We state that distinction explicitly rather than hiding the parity gap in `verify-feed`.
- Neither Python implementation walks every parent directory with `O_RDONLY | O_DIRECTORY | O_NOFOLLOW` (`openat`); `O_NOFOLLOW` guards the leaf file itself against symlink substitution.
