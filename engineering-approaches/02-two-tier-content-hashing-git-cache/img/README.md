# Images — Article #E02

All visuals ship as both `.png` (raster) and `.svg` (vector source).

## 1. Required Visuals

| File | Type | Dimensions | Purpose |
|:---|:---|:---|:---|
| `two-tier-cache.svg` / `.png` | Diagram | 1600x900 | Tier one (`st_mtime_ns`, `st_size`) feeding tier two (streamed SHA-256), then `update_cache`. |
| `cache-lifecycle.svg` / `.png` | Diagram | 1600x900 | `_load_cache` → `check_cache` → `update_cache` → `save_cache` → `prune`. |
| `cold-vs-warm.png` | Chart | 1200x800 | Wall time cold vs warm, labelled from observed data. |
| `chunk-stream.svg` / `.png` | Diagram | 1600x600 | 64 KB block streaming into `hashlib.sha256`. |

## 2. Style

- Palette: background `#ffffff`, ink `#1f2328`, accent `#0969da`, warning `#cf222e`.
- Every chart carries a caption stating the corpus size and filesystem type.

## 3. Accessibility

- Alt text in `publishing.md`; contrast >= 4.5:1.
