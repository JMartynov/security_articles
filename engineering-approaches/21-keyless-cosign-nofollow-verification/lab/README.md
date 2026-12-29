# Lab — Article #N02

Standalone reproduction harness for keyless Cosign bundle pre-validation, `O_NOFOLLOW` + `fstat` TOCTOU/symlink rejection, lazy `[sigstore]` loading, and cross-repo comparison with `mcp-vulnerabilities`.

## 1. Files

| File | Purpose |
|:---|:---|
| `demo_toctou_and_validation.py` | Reproduces naive symlink read vs. `O_NOFOLLOW` + `fstat` rejection (including post-`lstat` race simulation), `validate_sigstore_bundle` `oneof` checks, lazy `[sigstore]` fail-closed behavior, and `mcp-vulnerabilities` fallback parity. |
| `run_lab.sh` | Runs `demo_toctou_and_validation.py` using installed packages (for Stage 2 `labrunner`) or falls back to local `mcp-fingerprints` / `mcp-vulnerabilities` checkouts. |
| `observed_outputs.md` | Verbatim observed terminal outputs and test counts (`2026-12-27`). |

## 2. Running Locally

```bash
bash engineering-approaches/21-keyless-cosign-nofollow-verification/lab/run_lab.sh
```

## 3. Running in Stage 2 `labrunner` (Zero-Mount Lima VM)

Task 110 (`verify_sigstore_bundle_crypto`, `_read_regular_file_bytes`, `O_NOFOLLOW` + `fstat`) is on `mcp-fingerprints` `main` (`24d83d14` / `1.6.8`) ahead of PyPI `1.6.7`. Install from `main` inside the Lima guest:

```bash
pip install "mcp-fingerprints[sigstore] @ git+https://github.com/JMartynov/mcp-fingerprints.git@main" mcp-vulnerabilities
python3 demo_toctou_and_validation.py
```

## 4. Guardrails

- Uses only ephemeral `tempfile.TemporaryDirectory()` paths with harmless dummy data.
- Makes zero live network requests (uses offline mocked `sigstore` verifier boundary for Step 5 crypto simulation; live OIDC signing is covered in `.github/workflows/release.yml`).
