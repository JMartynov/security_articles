# Technical Background — Article #E02

**Verified:** `as of 2026-12-10` against `JMartynov/mcp-fingerprints`.
**Scope:** Read-only dossier of the passport cache and schema validator. No throughput figures are asserted without a qualifier.

---

## 1. Module Map

| Symbol Area | Path |
|:---|:---|
| Passport cache | `src/mcp_fingerprints/cache.py` |
| Passport schema validation | `src/mcp_fingerprints/schema_validator.py` |

## 2. `PassportCacheEngine`

| Method | Role |
|:---|:---|
| `_load_cache` | Reads the persisted cache file into memory. |
| `save_cache` | Writes the in-memory cache back to disk. |
| `_compute_sha256` | Streams a file through `hashlib.sha256` in 64 KB chunks and returns the hex digest. |
| `prune` | Removes cache entries whose source file no longer exists. |
| `check_cache` | Answers whether a path's cached digest still matches the current Git stat tuple. |
| `update_cache` | Records a new (stat tuple, digest) pair after validation. |

### Tier one — Git stat tuple

Tier one keys on `st_mtime_ns` (nanosecond mtime) and `st_size` from the working tree. A `git checkout` rewrites `st_mtime_ns` even when content is identical, so a tier-one hit means "no re-hash needed"; a tier-one miss means "re-hash", not "file changed".

### Tier two — streamed SHA-256

`_compute_sha256` reads the file in fixed 64 KB blocks so a large passport never lands in memory as one string. The digest is the authoritative content identity.

## 3. `PassportSchemaValidator`

| Method | Role |
|:---|:---|
| `validate_passport_dict` | Validates an already-parsed passport mapping. |
| `validate_file` | Reads and validates a single passport file. |
| `_validate_chunk` | Validates a batch/shard of passports. |
| `validate_directory` | Walks a directory and validates every passport it finds, delegating to `_validate_chunk`. |

## 4. Structural Patterns

- **`SHA256_PATTERN`** — regex that asserts a field is a well-formed 64-hex-character digest.
- **`PURL_PATTERN`** — regex that asserts a field is a well-formed package URL (PURL).

These are structural guards, not proofs: a syntactically valid digest can still describe the wrong content. That is exactly why the cache engine compares digests rather than trusting the field.

## 5. Correctness Invariant

> For every file, `check_cache(path)` returning `True` must imply that the tier-two digest of the file on disk equals the cached digest.

The article's golden test enforces this by comparing a `--no-cache` full pass against a cached pass over the same corpus.

## 6. Facts to Re-Verify Before Publication

- Whether the cache file format is JSON or another serialisation.
- The exact invalidation behaviour when only `st_size` matches but `st_mtime_ns` does not.
- Whether `validate_directory` recurses or only reads a flat directory.
- The chunk constant used by `_compute_sha256` (confirm 64 KB).
