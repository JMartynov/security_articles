# Technical Background — Article E18

- **Article ID:** `E18`
- **Baseline:** `mcp-vulnerabilities==1.7.79`, `mcp-fingerprints==1.4.34` (`as of 2026-12-10`)
- **Rule:** symbol names below are verified; *behavioral* claims (e.g. exact shard key derivation) must be read from source before drafting.

---

## 1. Verified Source Anchors

### Build side — data shaping

| Repo | Version | Path | Symbols |
|:---|:---|:---|:---|
| `JMartynov/mcp-vulnerabilities` | `1.7.79` | `src/mcp_vulnerabilities/site_builder.py` | `_normalize_catalog_url`, `_select_representative_version`, `_process_server_batch`, `_extract_advisory_severity`, `_resolve_advisory_details`, `_compute_composite_risk`, `build_site_parallel`, `build_static_site_data`, `build_site_data` |
| `JMartynov/mcp-fingerprints` | `1.4.34` | `scripts/generate_web_catalog.py` | `_safe_version_key`, `build_catalog_entry`, `compile_web_catalog`, `main` |

- `_normalize_catalog_url` — canonical URL form, so the same server does not appear under multiple spellings across shards.
- `_select_representative_version` — decides which version represents a server in catalog listings; the choice must be stable or shard contents churn on every build.
- `_process_server_batch` — the per-batch unit of work that makes `build_site_parallel` viable.
- `_extract_advisory_severity` / `_resolve_advisory_details` / `_compute_composite_risk` — the risk fields enriched into each entry before sharding.
- `_safe_version_key` — sort key that survives non-semver version strings.

### Client side — fetching and rendering

| Repo | Version | Path | Symbols |
|:---|:---|:---|:---|
| `JMartynov/mcp-fingerprints` | `1.4.34` | `web/app.js` | `parseSearchQuery`, `cardActiveVersions`, `openDrawers`, `drawerQueries`, `escapeHtml`, `getSafeId`, `getVisibleRange` |
| `JMartynov/mcp-fingerprints` | `1.4.34` | `web/sw.js` | `CACHE_NAME`, `ASSETS`, `fetchPromise` |

- `getVisibleRange` — the virtualization window; the single most important symbol for the "constant node count" claim.
- `parseSearchQuery` / `cardActiveVersions` / `openDrawers` / `drawerQueries` — the interaction state that must remain correct when rows are recycled by virtualization.
- `escapeHtml` / `getSafeId` — injection and id-collision safety, both of which get easier to get wrong once DOM nodes are reused.
- `CACHE_NAME` / `ASSETS` / `fetchPromise` — the cache contract: a versioned cache name, the precache manifest, and the in-flight fetch promise used for the stale-while-revalidate path.

## 2. The Three Levers, Precisely Stated

1. **Sharding (build time).** The catalog is emitted as multiple shard files rather than one payload. *Verify in `build_static_site_data`/`build_site_data` exactly how the 32 buckets are keyed and how many files are produced for a given dataset.*
2. **Stale-while-revalidate (runtime).** The service worker serves `CACHE_NAME` contents immediately and updates in the background via `fetchPromise`.
3. **Virtualization (render time).** `getVisibleRange` bounds how many rows exist in the DOM at once, independent of result-set size.

## 3. Metrics To Capture (do not publish until measured)

| Metric | How to obtain | Status |
|:---|:---|:---|
| Number of shard files and per-shard byte size | List build output dir; `du -b` per file | `pending capture` |
| Single-blob payload size (the "before") | Rebuild with sharding disabled or sum shards | `pending capture` |
| DOM node count with virtualization on vs. off | `document.querySelectorAll('*').length` in DevTools | `pending capture` |
| Time to interactive, cold vs. precached | DevTools performance profile, throttled | `pending capture` |
| Offline lookup success | DevTools "Offline" + reload | `pending capture` |

Record the dataset snapshot identifier alongside every number; these figures are dataset-dependent.

## 4. Explicitly Not Claimed
- That 32 is optimal. It is the shard count in this implementation; the trade-off section must say why more shards means more requests.
- Any timing improvement before a throttled profile is captured.
- That virtualization alone fixes search latency — parsing and filtering still scale with result size.

## 5. Re-Verification Checklist (before drafting)
1. `git -C mcp-vulnerabilities show v1.7.79:src/mcp_vulnerabilities/site_builder.py`
2. `git -C mcp-fingerprints show v1.4.34:web/app.js`
3. `git -C mcp-fingerprints show v1.4.34:web/sw.js`
4. `git -C mcp-fingerprints show v1.4.34:scripts/generate_web_catalog.py`
5. Confirm the shard key derivation and file naming before describing them concretely.
