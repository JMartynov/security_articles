---
id: N02
title: "Signing Data Feeds With Cosign—and Reading Bundles Without TOCTOU Races"
subtitle: "Keyless Cosign attestation for raw data archives and SBOMs, paired with O_NOFOLLOW + fstat verification in Python."
directory: engineering-approaches/21-keyless-cosign-nofollow-verification
audience: "P4: DevSecOps / CI-CD Pipeline Architect (Secondary: P3: Application Security (AppSec) Engineer)"
target_length: "~2,000 words"
status: Ready
tools_mentioned:
  - JMartynov/mcp-fingerprints
  - JMartynov/mcp-vulnerabilities
  - sigstore/cosign
  - sigstore/sigstore-python
substack_tags:
  - DevSecOps
  - Python
  - Supply Chain Security
  - Sigstore
  - Software Engineering
devto_tags:
  - devsecops
  - python
  - security
  - showdev
references_verified: 2026-12-27
---

# Signing Data Feeds With Cosign—and Reading Bundles Without TOCTOU Races

*Keyless Cosign attestation for raw data archives and SBOMs, paired with `O_NOFOLLOW` + `fstat` verification in Python.*

A release pipeline can run keyless Cosign on its Docker images while quietly shipping its nightly `passports.json.gz` feed and CycloneDX SBOM with only `SHA256SUMS.txt`—or a signing step masked by `|| true`. Even after teams add `.sigstore.json` bundles, a naive Python verifier that stats, parses, and verifies a path in separate calls leaves a symlink-swap window open before cryptography ever runs.

> **TL;DR:** Keyless `cosign sign-blob` binds GitHub OIDC identity and Rekor transparency proofs to raw data archives and CycloneDX SBOMs without long-lived secrets. On the consumer side, read files once with `O_NOFOLLOW` + `fstat`. Run pure-stdlib `oneof` bundle checks before lazy-loading `sigstore`, then pass raw UTF-8 text to `Bundle.from_json()` to avoid symlink TOCTOU traps and `sigstore` `4.6.0` parser crashes.

*While building [JMartynov/mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints)—an open-source MCP passport catalog (`6,784` passports as of `2026-12-27`)—and [JMartynov/mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities) (`1,046` OSV advisories as of `2026-12-27`), I needed to verify signed release feeds safely in downstream Python jobs. Here is the CI-to-consumer workflow verified in an isolated Ubuntu `24.04` Lima lab—and how any release pipeline can adopt it.*

---

## 1. Why "We Already Run Cosign" Misses Raw Data Feeds

Platform teams often lock down OCI container registries with keyless Cosign, then treat raw release attachments as second-class assets. Vulnerability feeds, catalog snapshots (`passports.json.gz`), and CycloneDX SBOMs (`sbom.cdx.json`) ship with a plain `SHA256SUMS.txt` file.

Checksums and keyless OIDC signatures answer two very different questions:

* **`SHA256SUMS.txt` proves byte integrity only:** If an attacker modifies both the feed archive and the checksum file on a compromised release mirror, every downstream SHA-256 check still passes.
* **Keyless Cosign proves CI provenance:** Fulcio binds an ephemeral X.509 certificate to the GitHub Actions OIDC token (`id-token: write`), and Rekor records an append-only transparency proof in a `.sigstore.json` bundle.

Worse, teams that bolt `cosign sign-blob` onto an existing release job often append `|| true` so transient Fulcio or network errors do not block releases. That single shell fallback silently ships unsigned release assets whenever OIDC fails.

---

## 2. Keyless Cosign on Raw Archives in GitHub Actions

In [.github/workflows/release.yml](https://github.com/JMartynov/mcp-fingerprints/blob/main/.github/workflows/release.yml) (updated in `mcp-fingerprints` `1.6.8`), release signing removes the legacy `|| true` fallback and exports plus signs both the compressed catalog feed and its CycloneDX 1.6 SBOM:

```yaml
- name: Install cosign
  if: github.event_name == 'release'
  uses: sigstore/cosign-installer@v4.1.4
  with:
    cosign-release: "v3.0.2"

- name: Upload release provenance assets
  if: github.event_name == 'release'
  env:
    GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
    TAG_NAME: ${{ github.event.release.tag_name }}
  run: |
    set -euo pipefail
    if [ ! -f passports.json.gz ]; then
      echo "::error::passports.json.gz is missing; cannot publish release provenance assets."
      exit 1
    fi
    mcp-fingerprints export-sbom --all --format cyclonedx --output sbom.cdx.json
    cosign sign-blob --yes --bundle sbom.cdx.json.sigstore.json sbom.cdx.json
    sha256sum passports.json.gz > SHA256SUMS.txt
    cosign sign-blob --yes --bundle passports.json.gz.sigstore.json passports.json.gz
    ASSETS=(
      "passports.json.gz"
      "SHA256SUMS.txt"
      "passports.json.gz.sigstore.json"
      "sbom.cdx.json"
      "sbom.cdx.json.sigstore.json"
    )
    gh release upload "${TAG_NAME}" "${ASSETS[@]}" --clobber
```

Four workflow details keep this producer stage predictable:

* **Pinned installer and binary:** `sigstore/cosign-installer@v4.1.4` pins `cosign-release: "v3.0.2"`, avoiding surprise CLI flag drift on hosted runners.
* **Fail-loud signing:** `set -euo pipefail` aborts the upload if `cosign sign-blob` fails (note that `pipefail` does not catch errors inside uncaptured `$(...)` substitutions unless assigned and checked explicitly).
* **Scoped asset set:** `SHA256SUMS.txt` and optional `RELEASE_DELTA.md` ship alongside for legacy checksum consumers; they do not carry separate `.sigstore.json` bundles in that asset list.
* **Job-level OIDC scope:** `release.yml` grants `id-token: write` on the `notify-downstream` job above these steps; keep `id-token: write` scoped strictly to the signing job rather than workflow-wide.

If your CI pipeline prefers pure-Python tooling over the Go `cosign` binary, `mcp-vulnerabilities` uses `sigstore/gh-action-sigstore-python@v3.0.0` in [.github/workflows/sign_release.yml](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/.github/workflows/sign_release.yml) to emit compatible `*.sigstore.json` bundles across wheels, `vulnerabilities.json.gz`, and `manifest.json`.

---

## 3. Why Naive Python Verifiers Leak Trust at the Filesystem Boundary

Fixing the CI producer only closes half the gap. If the downstream Python consumer reads mutable paths or passes a `json.load()` dictionary into `sigstore==4.6.0`, verification still fails open on symlink tricks or crashes at runtime.

Consider a typical consumer verifier written with `pathlib`:

```python
if bundle_path.exists() and validate_bundle(bundle_path):
    with open(bundle_path, "r", encoding="utf-8") as handle:
        bundle_data = json.load(handle)
    bundle = Bundle.from_json(bundle_data)
```

Three defects hide inside those four lines:

1. **Symlink traversal and TOCTOU races:** `Path.exists()` follows symlinks, and reading `bundle_path` twice (once for structural validation, once for `Bundle.from_json`) lets a local attacker swap the path between calls or redirect an unprivileged runner to read arbitrary regular files.
2. **Untrusted payloads reaching crypto parsers:** Without a pure-stdlib pre-check, corrupt UTF-8, oversized non-bundles, or ambiguous `dsseEnvelope` + `messageSignature` payloads hit third-party parsers first.
3. **`sigstore==4.6.0` `dict` vs. `str` crash:** Passing a `json.load()` `dict` to `Bundle.from_json()` fails in `sigstore==4.6.0` because its Pydantic model expects raw `str`, `bytes`, or `bytearray` JSON input.

In our isolated Ubuntu `24.04` Lima test (`lab-n02`, `Python 3.12.3`), `mcp-vulnerabilities` `1.8.34` (`mcp-vuln verify-feed`) hit this exact `sigstore==4.6.0` type error (`json_type`, exit code `2`) because `verifier.py` calls `json.load(f)` before `Bundle.from_json(bundle_data)`.

---

## 4. The Five-Stage `O_NOFOLLOW` + `fstat` + Lazy-Crypto Verifier

To close both the filesystem race and the dependency footprint problem, [src/mcp_fingerprints/sbom_exporter.py](https://github.com/JMartynov/mcp-fingerprints/blob/main/src/mcp_fingerprints/sbom_exporter.py) splits verification into five fail-closed stages inside `verify_sigstore_bundle_crypto()`.

![Keyless Cosign data-feed signing and five-stage TOCTOU-safe verification flow](img/cosign-nofollow-flow.png)

### Stage 1: Single-Read Descriptor-Bound File I/O

Both the bundle and artifact pass through `_read_regular_file_bytes()`, which binds validation and reading to a single kernel file descriptor:

```python
def _read_regular_file_bytes(path: Path, label: str) -> tuple[bytes | None, str | None]:
    """Read a regular non-symlink file once using ``O_NOFOLLOW`` + ``fstat``."""
    err = _inspect_regular_file(path, label)
    if err is not None:
        return None, err
    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0)
    try:
        fd = os.open(path, flags)
    except OSError as exc:
        return None, f"failed to read {label} file: {exc}"
    try:
        fst = os.fstat(fd)
        if not stat.S_ISREG(fst.st_mode):
            return None, f"{label} path must be a regular file: {path}"
        with os.fdopen(fd, "rb") as handle:
            fd = -1
            return handle.read(), None
    except OSError as exc:
        return None, f"failed to read {label} file: {exc}"
    finally:
        if fd >= 0:
            os.close(fd)
```

First, `_inspect_regular_file()` calls `path.lstat()` to reject missing paths, symlinks (`S_ISLNK`), and directories cleanly. Next, `os.open()` sets `O_NOFOLLOW` so the kernel returns `ELOOP` if a symlink appears after `lstat()`, and `os.fstat(fd)` verifies `S_ISREG` on that exact open descriptor.

### Stages 2–5: Structural Pre-Check, SAN Policy, Lazy `[sigstore]`, and Verify

Once `bundle_bytes` is read once and decoded as strict UTF-8 (`UnicodeDecodeError` fails closed), `verify_sigstore_bundle_crypto()` runs four sequential gates:

* **Stage 2 (`validate_sigstore_bundle`):** Pure-stdlib checks require a JSON object, `mediaType` starting with `application/vnd.dev.sigstore.bundle`, a non-empty `verificationMaterial` object, and strict `oneof` (exactly one non-empty dict of `dsseEnvelope` or `messageSignature`—never both and never omitted).
* **Stage 3 (`_inspect_regular_file` + OIDC constraints):** Checks the artifact path early, trims whitespace on `expected_identity` and `expected_oidc_issuer`, and rejects blank strings (`expected_identity` uses exact SAN equality, not regex).
* **Stage 4 (`_load_sigstore`):** Imports `sigstore>=4.0.0` lazily only after Stages 1–3 pass, distinguishing `ModuleNotFoundError` (extra not installed) from partial `ImportError` (incompatible package).
* **Stage 5 (Atomic artifact read + crypto verify):** Reads `artifact` once via `_read_regular_file_bytes()`, passes the already-validated `bundle_raw` string directly to `Bundle.from_json(bundle_raw)`, and calls `Verifier.production(offline=offline).verify_artifact(...)`.

### POSIX and Runtime Caveats

Keep four low-level boundaries in mind before copying this helper into your own codebase:

* **Descriptor ownership:** Assigning `fd = -1` immediately after `os.fdopen(fd, "rb")` prevents `finally: os.close(fd)` from double-closing a descriptor owned by Python's file object.
* **FIFOs before `fstat`:** Opening a named pipe without `os.O_NONBLOCK` can block inside `os.open()` before `os.fstat(fd)` checks `S_ISREG`, so add `O_NONBLOCK` if untrusted directories can host FIFOs.
* **Bundle size ceiling:** Reading `handle.read()` before UTF-8 decoding assumes bounded bundle sizes; enforce an `fst.st_size` cap if bundles are fetched from untrusted third parties.
* **Pre-filter vs. trust policy:** Prefix-matching `mediaType` in `validate_sigstore_bundle()` is only a cheap structural filter; actual checkpoint and Rekor inclusion validation happens inside `sigstore`.

---

## 5. Fail-Closed vs. Integrity-Only Fallback (`lab-n02` Verification)

How should a CLI behave when the optional `sigstore` extra is omitted from a slim container image? Comparing `mcp-fingerprints` (`1.6.8`) against `mcp-vulnerabilities` (`1.8.34`) inside a zero-mount Ubuntu `24.04` Lima VM (`lab-n02`, `mounts: []`) highlights the exact trade-off:

| Property | `mcp-fingerprints` | `mcp-vulnerabilities` | Naive `open()` |
| :--- | :--- | :--- | :--- |
| Symlink & `O_NOFOLLOW` guard | Yes (`lstat` + `fstat`) | No (`open()`) | No |
| `oneof` bundle pre-check | Yes (pure-stdlib) | No | No |
| Missing `[sigstore]` behavior | Fails closed | `sha256-manifest` fallback | Crashes (`ImportError`) |
| Strict `sigstore` toggle | Always fail-closed | `require_sigstore=True` | Caller-dependent |

First, I provisioned `/tmp/venv` without `[sigstore]` (`mcp-fingerprints==1.6.8` and `mcp-vulnerabilities==1.8.34` from PyPI) to observe base-install behavior:

```bash
/tmp/venv/bin/mcp-vuln verify-feed \
  --feed /tmp/work/feed_test/vulnerabilities.json.gz \
  --manifest /tmp/work/feed_test/manifest.json \
  --bundle /tmp/work/feed_test/vulnerabilities.json.gz.sigstore.json \
  --json
```

![Base-install fail-closed vs sha256-manifest fallback in Ubuntu 24.04 Lima VM](img/labrunner-base-fallback.png)

Notice the difference: `verify_sigstore_bundle_crypto()` refuses to verify without `sigstore` (`False`), whereas `mcp-vuln verify-feed` defaults to `require_sigstore=False` and falls back to `"sha256-manifest"`. That fallback is an **integrity-only downgrade**—it checks local `manifest.json` digests without verifying OIDC identity or Rekor proofs unless callers pass `require_sigstore=True`.

Next, I installed `mcp-fingerprints[sigstore]==1.6.8` (`sigstore==4.6.0`) inside `/tmp/venv` and ran the standalone TOCTOU and validation harness:

```bash
/tmp/venv/bin/python /tmp/work/demo_toctou_and_validation.py
```

![TOCTOU symlink rejection, oneof checks, and lazy sigstore lab output in lab-n02](img/labrunner-toctou-crypto.png)

*Scope note: In the `lab-n02` capture above, mocked `sigstore` objects exercise the positive verification path, while real `sigstore==4.6.0` (`offline=True`) confirms fail-closed bundle parsing without live Fulcio/Rekor network calls (which run in release CI).*

All four lab stages passed in `0.0283s`, including `[Errno 40] Too many levels of symbolic links` (`ELOOP`) when simulating a symlink swap after `lstat()`, `oneof` dual-field rejection, and `Bundle.from_json(bundle_raw)` validation under `sigstore==4.6.0`. A tampered feed against `manifest.json` also failed cleanly with exit code `1` (`Checksum mismatch error`).

---

## 6. Honest Limitations & What to Do on Monday

Before adopting this pattern, account for four real boundaries:

* **Leaf-only `O_NOFOLLOW` and Windows:** `os.O_NOFOLLOW` rejects symlinks on the final filename, not symlinked parent directories (which require directory-fd `openat` traversal), and `getattr(os, "O_NOFOLLOW", 0)` evaluates to `0` on Windows.
* **TUF trust roots (`offline=False` vs. `True`):** Default `offline=False` refreshes TUF metadata over the network; `offline=True` avoids network calls in air-gapped CI but fails closed if pre-provisioned TUF roots expire.
* **Exact SAN identity coupling:** Exact SAN matching (`...@refs/tags/v1.6.8`) avoids wildcard regex bugs, so consumers must parameterize or update the expected tag ref across releases.
* **Cross-repo parity gap:** As of `2026-12-27`, `mcp-vulnerabilities` (`verifier.py`) still lacks `O_NOFOLLOW`/`fstat` guards and passes a `dict` to `Bundle.from_json()`, which breaks under `sigstore==4.6.0`.

### Source Code & Reproducible Demo

* **Release signing & Python verifier (`mcp-fingerprints`):** [.github/workflows/release.yml](https://github.com/JMartynov/mcp-fingerprints/blob/main/.github/workflows/release.yml), [src/mcp_fingerprints/sbom_exporter.py](https://github.com/JMartynov/mcp-fingerprints/blob/main/src/mcp_fingerprints/sbom_exporter.py), and [tests/test_sbom_exporter.py](https://github.com/JMartynov/mcp-fingerprints/blob/main/tests/test_sbom_exporter.py)
* **Pure-Python release signing (`mcp-vulnerabilities`):** [.github/workflows/sign_release.yml](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/.github/workflows/sign_release.yml) and [src/mcp_vulnerabilities/attestation/verifier.py](https://github.com/JMartynov/mcp-vulnerabilities/blob/main/src/mcp_vulnerabilities/attestation/verifier.py)
* **Standalone TOCTOU & verification lab (`security_articles`):** [lab/demo_toctou_and_validation.py](https://github.com/JMartynov/security_articles/blob/main/engineering-approaches/21-keyless-cosign-nofollow-verification/lab/demo_toctou_and_validation.py) and [lab/run_lab.sh](https://github.com/JMartynov/security_articles/blob/main/engineering-approaches/21-keyless-cosign-nofollow-verification/lab/run_lab.sh)

### What to Do on Monday

1. **5 minutes — Audit release workflows for silent skips and unsigned feeds:**
   ```bash
   grep -rn "|| true" .github/workflows/
   ```
   Check every uploaded `.gz`, `.tar.gz`, and `.cdx.json` release asset to confirm it ships a matching `.sigstore.json` bundle.
2. **30 minutes — Scope OIDC permissions and lock Python file reads:**
   Move `permissions: { id-token: write }` to the signing job only, add `set -euo pipefail`, and pin `sigstore/cosign-installer` and `cosign-release`. In Python, replace `Path.exists()` + `open()` with `os.open(..., os.O_RDONLY | os.O_NOFOLLOW)` + `os.fstat(fd)`. Pass raw UTF-8 `str`/`bytes` (never `json.load()` dicts) to `Bundle.from_json()`.
3. **Ongoing — Gate PRs with a TOCTOU and fail-closed regression test:**
   Add a `pytest` suite (modeled on [tests/test_sbom_exporter.py](https://github.com/JMartynov/mcp-fingerprints/blob/main/tests/test_sbom_exporter.py), `31 passed in 0.14s`) asserting that symlinked bundles/artifacts fail closed, dual `dsseEnvelope` + `messageSignature` bundles fail structural `oneof` checks, and production consumers require `sigstore` instead of silently downgrading to checksums.

---

*About the tools: I created and actively maintain [JMartynov/mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) (an open-source MCP server passport and tool-signature catalog) and [JMartynov/mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities) (an open-source MCP security scanner and OSV advisory database), which serve to inventory, fingerprint, and audit MCP servers across developer fleets and CI pipelines. You're welcome to have a look at the repositories, try them out, or share feedback if you're building in this space.*
