# Plan — Article #E02: Two-Tier Content Hashing: A Git-Stat-Keyed Cache for MCP Passport Validation

- **Article ID:** `#E02`
- **Track & Directory:** `engineering-approaches/02-two-tier-content-hashing-git-cache/`
- **Target Audience:** `P1` — Tool, SDK & framework builders *(Secondary: `P4` — CI/CD & DevSecOps automation)*
- **Target Length:** `~2,000 words`
- **Target Platforms:** `Medium`, `Substack`, `Dev.to`, `Hacker News / Reddit`, `LinkedIn / X`
- **Source Anchors:** `mcp-fingerprints` — `src/mcp_fingerprints/cache.py`, `src/mcp_fingerprints/schema_validator.py`
- **Approved Score:** `37 / 40`

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P1` — Engineers who maintain validation tooling and CI gates over large MCP passport corpora.
- **Kind of People & Stack:** Python maintainers running schema validation over thousands of JSON passports inside Git checkouts; `hashlib`, `pathlib`, `json`, `pytest`, GitHub Actions.
- **Working Scenario:** A CI job validates a large passport corpus on every push. A naive implementation re-reads and re-hashes every file, and the job time scales with corpus size rather than with the diff.
- **Active Task / Goal:** Skip unchanged files using Git's own metadata, then prove the fast path still produces the same SHA-256 as a full re-hash.
- **Current Workflow & Pain Points:** Full re-hash per run; cache invalidation is all-or-nothing; a partial write or a touched-but-unchanged file either misses the cache or masks a real change.
- **How This Article Resolves It:** `PassportCacheEngine` keyed on `st_mtime_ns` and `st_size` as tier one, reconciled against a streamed 64 KB `hashlib.sha256` digest as tier two, with `prune`, `check_cache`, and `update_cache` maintaining consistency.
- **Concrete Before → After:**
  - **Before:** Every CI run re-hashes the whole corpus; runtime grows with file count.
  - **After:** Only files whose Git stat tuple changed are re-hashed; the tier-two digest guarantees the cache cannot silently drift from the file contents.

---

## 1. Core Idea & Value for Readers

Two-tier caching is not "hash less"; it is "hash less often, and verify what you skipped". Git already tracks the cheapest possible change signal. Layer a cryptographic digest on top and you get a cache that is O(diff) in the common case and O(corpus) only when you ask for it.

## 2. Opening Hook (Third-Person / Hypothetical Guardrail)

> "Imagine a release engineer who adds one passport file and watches the entire corpus re-validate before the diff is even read. The bottleneck is not the schema; it is re-hashing files that never changed."

- **Framing Check:** Hypothetical engineer; no fabricated incident. Corpus scale is stated as a range to be measured, not as an invented benchmark.

## 3. Section-by-Section Outline

1. **The failure mode** — why content-addressed validation does O(n) work per run.
2. **Why naive fixes fail** — mtime alone is coarse; size alone collides; a single "dirty" flag drops the whole cache.
3. **The two-tier engine** — `PassportCacheEngine._compute_sha256` streamed in 64 KB chunks; `_load_cache`/`save_cache`; `check_cache`/`update_cache` reconciliation; `prune` for removed files; `PassportSchemaValidator.validate_passport_dict`, `validate_file`, `_validate_chunk`, `validate_directory`; `SHA256_PATTERN` and `PURL_PATTERN` as structural guards.
4. **Trade-offs and verification** — cache poisoning, `git checkout` rewriting `st_mtime_ns`, sub-second writes, and a golden test that the fast path equals the slow path.
5. **Monday-morning checklist** — key on the Git stat tuple, stream the digest, prune on delete, and always expose a `--no-cache` escape hatch.

## 4. Multi-Platform Formatting Pre-Check

- **Medium (`medium-publish`):** No Markdown pipe tables; no nested `<ul>`/`<ol>`; convert with `render_medium.py`.
- **Substack (`substack-publish`):** Subtitle `<= 255` chars (verified: **135**); no tables; no `<a><code>...</code></a>` links; no language-tagged `text` fences.
- **Dev.to (`devto-publish`):** Title `<= 128` chars; tags `python`, `hashing`, `performance`, `git`.
- **HN / Reddit (`hn-reddit-publish`):** HN title `<= 80` chars; GFM tables allowed on Reddit.
- **Social (`social-publish`):** LinkedIn `<= 3,000`; X `<= 280` per post, max 2 hashtags.

## 5. GitHub Repositories & Standards to Reference

- **Source / Promoted Repos (<= 3 mentions):** `JMartynov/mcp-fingerprints`.
- **External References / Standards:** NIST FIPS 180-4 (SHA-256), Git index metadata (`st_mtime_ns`, `st_size`), PURL specification, JSON Schema.

## 6. Local Files in This Article Folder

- `plan.md` — This editorial plan.
- `technical_background.md` — Verified dossier of cache and validator symbols.
- `scenario_report.md` — Corpus-scale benchmark plan and commands.
- `lab/` — Reproduction scripts and `observed_outputs.md`.
- `img/` — Cache-tier diagrams and timing charts (`.png` + `.svg`).
- `publishing.md` — Platform metadata and review log.
