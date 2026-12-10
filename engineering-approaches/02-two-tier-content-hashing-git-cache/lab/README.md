# Lab — Article #E02

Reproduction harness for the two-tier passport cache. Scripts are specified here and added with the draft.

## 1. Script Plan

| Script | Purpose |
|:---|:---|
| `seed_corpus.py` | Copies a passport corpus into a scratch directory under a local Git repo. |
| `cold_pass.py` | Runs validation with `--no-cache` and times it. |
| `warm_pass.py` | Touches one file, runs validation with the cache, and counts `_compute_sha256` calls. |
| `touch_all_no_change.py` | Rewrites `st_mtime_ns` on every file via `git checkout` without content change. |
| `verify_digest_equality.py` | Diffs cached digests against a full re-hash for every file. |

## 2. Commands

```bash
python lab/seed_corpus.py --src <passports> --dst /tmp/mcp-corpus
python lab/cold_pass.py /tmp/mcp-corpus
python lab/warm_pass.py /tmp/mcp-corpus
python lab/touch_all_no_change.py /tmp/mcp-corpus
python lab/verify_digest_equality.py /tmp/mcp-corpus
```

## 3. Expected Artefacts

- `observed_outputs.md` — cold vs warm wall times, re-hash counts, digest-equality result.
- Before/after timing chart source for `img/`.

## 4. Guardrails

- Never benchmark on a network filesystem; record the filesystem type.
- Reset the cache between cold runs.
- Keep the corpus identical across cold and warm runs by pinning the Git commit.
