#!/usr/bin/env python3
"""Reproducible lab for Article #N02: TOCTOU-safe Sigstore bundle verification.

Demonstrates:
1. Naive stat()+open() symlink traversal vs. lstat() + O_NOFOLLOW + fstat().
2. Simulated post-lstat() race swap caught atomically by kernel O_NOFOLLOW (ELOOP).
3. Pure-stdlib validate_sigstore_bundle() oneof (dsseEnvelope XOR messageSignature) checks.
4. Lazy [sigstore] optional-extra loading (missing vs. incompatible vs. valid)
   and deterministic sha256-manifest fallback vs. require_sigstore=True in mcp-vulnerabilities.
"""

from __future__ import annotations

import contextlib
import hashlib
import json
import sys
import tempfile
import time
import types
from pathlib import Path
from unittest.mock import patch

from mcp_fingerprints.sbom_exporter import (
    _read_regular_file_bytes,
    build_sigstore_attestation_metadata,
    validate_sigstore_bundle,
    verify_sigstore_bundle_crypto,
)


@contextlib.contextmanager
def temporary_modules(overrides: dict[str, types.ModuleType | None]):
    saved = {name: sys.modules.get(name, ...) for name in overrides}
    try:
        for name, mod in overrides.items():
            sys.modules[name] = mod  # type: ignore[assignment]
        yield
    finally:
        for name, orig in saved.items():
            if orig is ...:
                sys.modules.pop(name, None)
            else:
                sys.modules[name] = orig  # type: ignore[assignment]


def _make_fake_sigstore_modules() -> tuple[dict[str, types.ModuleType], dict[str, object]]:
    recorded: dict[str, object] = {}

    class FakeBundle:
        @classmethod
        def from_json(cls, raw: str) -> dict[str, str]:
            recorded["bundle_raw_len"] = len(raw)
            return {"parsed": raw}

    class FakeIdentity:
        def __init__(self, *, identity: str, issuer: str) -> None:
            recorded["identity"] = identity
            recorded["issuer"] = issuer

    class FakeVerifier:
        @classmethod
        def production(cls, *, offline: bool = False) -> FakeVerifier:
            recorded["offline"] = offline
            return cls()

        def verify_artifact(self, *, input_: bytes, bundle: object, policy: object) -> None:
            recorded["artifact_sha256"] = hashlib.sha256(input_).hexdigest()

    sigstore_mod = types.ModuleType("sigstore")
    models_mod = types.ModuleType("sigstore.models")
    verify_mod = types.ModuleType("sigstore.verify")
    policy_mod = types.ModuleType("sigstore.verify.policy")

    models_mod.Bundle = FakeBundle  # type: ignore[attr-defined]
    verify_mod.Verifier = FakeVerifier  # type: ignore[attr-defined]
    policy_mod.Identity = FakeIdentity  # type: ignore[attr-defined]

    return {
        "sigstore": sigstore_mod,
        "sigstore.models": models_mod,
        "sigstore.verify": verify_mod,
        "sigstore.verify.policy": policy_mod,
    }, recorded


def run_demo_1_toctou_and_symlinks(tmp: Path) -> None:
    print("=== [1/4] Symlink & Post-lstat TOCTOU Trap (O_NOFOLLOW + fstat) ===")
    artifact = tmp / "passports.json.gz"
    artifact.write_bytes(b"fake-gzip-feed-bytes")

    secret_stub = tmp / "host_secret_stub.txt"
    secret_stub.write_text("DUMMY_SECRET=do_not_read_via_symlink", encoding="utf-8")

    bundle_link = tmp / "evil_bundle.sigstore.json"
    bundle_link.symlink_to(secret_stub)

    # Naive verifier pattern: checks exists() and calls open()
    naive_exists = bundle_link.exists()
    naive_bytes = bundle_link.read_text(encoding="utf-8")
    print(f"Naive exists()+open() on symlink -> exists={naive_exists}, read={naive_bytes!r}")

    # Hardened reader: lstat() + O_NOFOLLOW + fstat()
    ok_sym, err_sym = verify_sigstore_bundle_crypto(
        artifact,
        bundle_link,
        expected_identity="https://github.com/JMartynov/mcp-fingerprints/.github/workflows/release.yml@refs/tags/v1.6.8",
        expected_oidc_issuer="https://token.actions.githubusercontent.com",
    )
    assert ok_sym is False
    print(f"Hardened symlink bundle rejected -> ok={ok_sym}, errors={err_sym}")

    # Directory rejection
    bundle_dir = tmp / "dir_bundle"
    bundle_dir.mkdir()
    ok_dir, err_dir = verify_sigstore_bundle_crypto(
        artifact,
        bundle_dir,
        expected_identity="id",
        expected_oidc_issuer="https://token.actions.githubusercontent.com",
    )
    assert ok_dir is False
    print(f"Hardened directory rejected      -> ok={ok_dir}, errors={err_dir}")

    # Simulate a TOCTOU race where path turns into a symlink AFTER _inspect_regular_file()
    with patch("mcp_fingerprints.sbom_exporter._inspect_regular_file", return_value=None):
        data, race_err = _read_regular_file_bytes(bundle_link, "sigstore bundle")
    assert data is None and race_err is not None
    print(f"Post-lstat race caught by O_NOFOLLOW -> data={data}, err={race_err}")


def run_demo_2_structural_oneof(tmp: Path) -> Path:
    print("\n=== [2/4] Pure-Stdlib validate_sigstore_bundle() & oneof Enforcement ===")
    valid_dsse = {
        "mediaType": "application/vnd.dev.sigstore.bundle.v0.3+json",
        "verificationMaterial": {"x509CertificateChain": {"certificates": []}},
        "dsseEnvelope": {"payload": "e30=", "payloadType": "application/vnd.in-toto+json"},
    }
    valid_msg = {
        "mediaType": "application/vnd.dev.sigstore.bundle+json;version=0.2",
        "verificationMaterial": {"content": {"$case": "x509CertificateChain"}},
        "messageSignature": {"signature": "YWJj"},
    }
    dual_envelope = {
        "mediaType": "application/vnd.dev.sigstore.bundle.v0.3+json",
        "verificationMaterial": {"k": "v"},
        "dsseEnvelope": {"payload": "abc"},
        "messageSignature": {"signature": "xyz"},
    }

    for label, payload in [
        ("valid_dsse", valid_dsse),
        ("valid_msg", valid_msg),
        ("dual_oneof_violation", dual_envelope),
        ("wrong_mediatype", {**valid_dsse, "mediaType": "application/json"}),
        ("empty_verificationMaterial", {**valid_dsse, "verificationMaterial": {}}),
    ]:
        ok, errs = validate_sigstore_bundle(payload)
        print(f"  {label:<28} -> ok={str(ok):<5} errors={errs}")

    binary_bundle = tmp / "binary.sigstore.json"
    binary_bundle.write_bytes(b"\xff\xfe\x00\x01")
    ok_bin, errs_bin = validate_sigstore_bundle(binary_bundle)
    assert ok_bin is False
    print(f"  {'invalid_utf8_bytes':<28} -> ok={str(ok_bin):<5} errors={errs_bin}")

    meta = build_sigstore_attestation_metadata(
        {"bomFormat": "CycloneDX", "specVersion": "1.6"},
        sigstore_bundle="sbom.cdx.json.sigstore.json",
        sigstore_identity="https://github.com/JMartynov/mcp-fingerprints/.github/workflows/release.yml@refs/tags/v1.6.8",
        sigstore_issuer="https://token.actions.githubusercontent.com",
    )
    print(f"  attestation metadata sha256  -> {meta['subject_sha256']}")

    bundle_path = tmp / "passports.json.gz.sigstore.json"
    bundle_path.write_text(json.dumps(valid_msg), encoding="utf-8")
    return bundle_path


def run_demo_3_lazy_sigstore(tmp: Path, bundle_path: Path) -> None:
    print("\n=== [3/4] Lazy [sigstore] Loading & Fail-Closed SAN/Issuer Policy ===")
    artifact = tmp / "passports.json.gz"
    identity = "https://github.com/JMartynov/mcp-fingerprints/.github/workflows/release.yml@refs/tags/v1.6.8"
    issuer = "https://token.actions.githubusercontent.com"

    with temporary_modules({"sigstore": None}):
        ok_missing, err_missing = verify_sigstore_bundle_crypto(
            artifact,
            bundle_path,
            expected_identity=identity,
            expected_oidc_issuer=issuer,
        )
    assert ok_missing is False
    print(f"Missing sigstore extra     -> ok={ok_missing}, errors={err_missing}")

    with temporary_modules({"sigstore": types.ModuleType("sigstore"), "sigstore.models": None}):
        ok_incompat, err_incompat = verify_sigstore_bundle_crypto(
            artifact,
            bundle_path,
            expected_identity=identity,
            expected_oidc_issuer=issuer,
        )
    assert ok_incompat is False
    print(f"Incompatible sigstore pkg  -> ok={ok_incompat}, errors={err_incompat}")

    fake_mods, recorded = _make_fake_sigstore_modules()
    with temporary_modules(fake_mods):  # type: ignore[arg-type]
        ok_blank, err_blank = verify_sigstore_bundle_crypto(
            artifact,
            bundle_path,
            expected_identity="   ",
            expected_oidc_issuer="",
        )
        assert ok_blank is False
        print(f"Blank identity/issuer      -> ok={ok_blank}, errors={err_blank}")

        ok_pass, err_pass = verify_sigstore_bundle_crypto(
            artifact,
            bundle_path,
            expected_identity=f"  {identity} \n",
            expected_oidc_issuer=f" {issuer}\t",
            offline=True,
        )
    assert ok_pass is True and err_pass == []
    print(f"Valid mocked crypto verify -> ok={ok_pass}, offline={recorded['offline']}, trimmed_id={recorded['identity']}")


def run_demo_4_cross_repo_parity(tmp: Path, bundle_path: Path) -> None:
    print("\n=== [4/4] Cross-Repo Comparison: mcp-vulnerabilities verify_sigstore_bundle ===")
    try:
        from mcp_vulnerabilities.attestation.manifest import generate_catalog_manifest
        from mcp_vulnerabilities.attestation.verifier import verify_sigstore_bundle
    except ImportError as exc:
        print(f"mcp-vulnerabilities not on sys.path ({exc}); skipping parity check.")
        return

    feed_dir = tmp / "feed"
    feed_dir.mkdir()
    feed_file = feed_dir / "vulnerabilities.json.gz"
    feed_file.write_bytes(b"sample-vuln-feed-bytes")
    generate_catalog_manifest(feed_dir)

    with temporary_modules({"sigstore": None}):
        res_fallback = verify_sigstore_bundle(feed_file, bundle_path, require_sigstore=False)
        res_strict = verify_sigstore_bundle(feed_file, bundle_path, require_sigstore=True)

    print(
        f"require_sigstore=False -> verified={res_fallback['verified']}, "
        f"method={res_fallback['method']}, reason={res_fallback['reason']}"
    )
    print(
        f"require_sigstore=True  -> verified={res_strict['verified']}, "
        f"method={res_strict['method']}, reason={res_strict['reason']}"
    )
    assert res_fallback["verified"] is True and res_fallback["method"] == "sha256-manifest"
    assert res_strict["verified"] is False and res_strict["method"] == "sigstore-required"


def main() -> int:
    start = time.perf_counter()
    with tempfile.TemporaryDirectory(prefix="n02_cosign_lab_") as tmp_dir:
        tmp = Path(tmp_dir)
        run_demo_1_toctou_and_symlinks(tmp)
        bundle_path = run_demo_2_structural_oneof(tmp)
        run_demo_3_lazy_sigstore(tmp, bundle_path)
        run_demo_4_cross_repo_parity(tmp, bundle_path)
    elapsed = time.perf_counter() - start
    print(f"\nALL LAB ASSERTIONS PASSED in {elapsed:.4f}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
