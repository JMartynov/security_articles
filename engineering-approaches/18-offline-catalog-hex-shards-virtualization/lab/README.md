# Lab — Article E18: Offline Catalog Shards, SWR, and Virtualization

Measurement harness for the three levers. All scripts operate on a locally built site; none writes to a repository.

- **Baseline:** `mcp-vulnerabilities==1.7.79`, `mcp-fingerprints==1.4.34` (`as of 2026-12-10`)
- **Snapshot discipline:** every output file records the dataset snapshot id in its header.

---

## Scripts

### `01-list-shards.sh`
Lists emitted shard files with byte sizes and a total.
- Proves the shard count for the current snapshot.
- Refuses to run if the site directory contains a single monolithic catalog file only (indicates sharding was not applied).

### `02-node-count.js`
Snippet pasted into the DevTools console; counts `document.querySelectorAll('*').length` with virtualization toggled on and off at a fixed scroll offset.
- Reads `lab/query.txt` for the fixed query string so both runs are comparable.

### `03-offline-check.js`
Console procedure: confirm the service worker is active, list `caches.keys()` (should include the `CACHE_NAME` value), then reload with "Offline" enabled and report resolved vs. failed requests.

### `04-perf-capture.md`
Step-by-step DevTools recipe (throttle profile, disable-cache, export path). Written as a checklist so two runs are actually comparable.

### `05-simulate-swr-staleness.sh`
Serves the built site, then swaps one shard file for a modified copy to observe the stale-while-revalidate window: the first load should serve the cached shard, the background fetch should update it.

## Conventions

- One browser version per capture batch; record it in `scenario_report.md` §1.
- Never aggregate timings across snapshots.
- A failed offline reload is recorded as a result, not worked around.
