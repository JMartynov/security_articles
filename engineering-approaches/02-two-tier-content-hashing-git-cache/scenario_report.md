# Scenario Report — Article #E02

**Status:** `Planned` — corpus-scale numbers are targets, not measurements.
**Qualifier:** Replace every *planned* cell with captured output from `lab/observed_outputs.md` before publication.

---

## 1. Environment

| Component | Value |
|:---|:---|
| OS | macOS 15 (arm64); Ubuntu 24.04 CI runner |
| Python | 3.12 |
| Repo | `JMartynov/mcp-fingerprints` @ `as of 2026-12-10` |
| Modules | `src/mcp_fingerprints/cache.py`, `src/mcp_fingerprints/schema_validator.py` |
| Corpus | The repository's shipped passport corpus (count recorded at run time, not assumed) |

## 2. Reproduction Commands

```bash
# Cold: no cache present
python -m mcp_fingerprints.schema_validator --dir <corpus> --no-cache

# Warm: cache present, one file modified
git -C <corpus> status
python -m mcp_fingerprints.schema_validator --dir <corpus>

# Force tier-two re-hash of everything
python -m mcp_fingerprints.schema_validator --dir <corpus> --no-cache
```

## 3. Planned Measurements

| Metric | Target | Method |
|:---|:---|:---|
| Cold validation wall time | *planned* | `time` around the `--no-cache` run |
| Warm validation wall time (1 changed file) | *planned* | `time` around the cached run |
| Files re-hashed (warm) | *planned* one | Instrumented `_compute_sha256` call counter |
| Digest equality (cached vs full) | *planned* 100% | Golden test diff |
| `prune` removals after deleting N files | *planned* N | Cache diff before/after |

## 4. Control Experiment

Run a warm pass after `git checkout` touches every file without changing content. Tier one misses on every path; tier two should confirm identical digests — demonstrating that a miss is not a false "changed" verdict.

## 5. Guardrails

- Report the corpus file count at measurement time; never hardcode a catalogue number as if measured.
- Record CPU model and filesystem (APFS vs ext4) alongside timings.
