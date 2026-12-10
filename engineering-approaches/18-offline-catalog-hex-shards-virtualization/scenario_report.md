# Scenario Report — Article E18

- **Article ID:** `E18`
- **Scenario:** Measure a catalog UI before/after sharding, service-worker caching, and DOM virtualization on the same dataset snapshot.
- **Baseline:** `mcp-vulnerabilities==1.7.79`, `mcp-fingerprints==1.4.34` (`as of 2026-12-10`)
- **Dataset snapshot:** record the exact commit/dataset id — every number below is snapshot-dependent
- **Status:** `Planned` — outputs to be captured by running `lab/`

---

## 1. Environment

```text
Node:            record `node --version`
Python:          record `python3 --version`
Browser:         record exact version (devtools performance capture)
Throttling:      "Fast 3G" profile, cold cache for each cold-run
Viewport:        1280x800 and 390x844 (mobile) — same device pixel ratio
Serve:           `python3 -m http.server` over the built site (record port)
```

## 2. Prerequisites

- Built site available locally (`build_static_site_data` / `build_site_data` output).
- Service worker registration confirmed in DevTools → Application → Service Workers.
- A fixed search query and a fixed scroll position recorded in `lab/query.txt`, so both runs measure the same interaction.

## 3. Reproduction Steps

### 3.1 Enumerate shards
```bash
bash lab/01-list-shards.sh <built-site-dir>
```
Prints shard filenames and byte sizes. Confirms the shard count actually emitted for this snapshot.

### 3.2 Cold-load profile (cache disabled)
DevTools → Network → "Disable cache", Performance recording, load the catalog, run the scripted query. Export the profile JSON.

### 3.3 Warm-load and offline
Reload once to populate the service worker cache, then toggle DevTools "Offline" and reload. Record whether the shell and the required shard resolve.

### 3.4 DOM node count
```js
document.querySelectorAll('*').length
```
Run with virtualization toggled on and off, at the same scroll offset and the same query.

## 4. Raw Outputs

> Paste verbatim. Include the browser version and dataset snapshot above each block.

### 4.1 Shard inventory (step 3.1)
```text
(output pending capture)
```

### 4.2 Cold-load performance summary (step 3.2)
```text
(output pending capture)
```

### 4.3 Warm + offline behavior (step 3.3)
```text
(output pending capture)
```

### 4.4 DOM node counts (step 3.4)
```text
(output pending capture)
```

## 5. Observations

Required after capture:
- Whether a single shard fetch is materially smaller than the full payload for this snapshot.
- Whether the offline path serves a stale-but-usable shell, and what the stale window is.
- Whether DOM node count is flat as the result set grows, or merely smaller.
- Any correctness regression observed under virtualization (lost scroll position, duplicate ids, broken drawer state).

## 6. What Would Falsify This Article

- Node count scaling linearly with result size despite virtualization.
- Offline reload failing to resolve the shell or the required shard.
- Shard fetches producing more total bytes than the single payload for the common query.
- A correctness bug attributable to virtualization that outweighs the latency gain.
