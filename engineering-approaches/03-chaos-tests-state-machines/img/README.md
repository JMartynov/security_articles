# Images — Article #E03

All visuals ship as both `.png` (raster) and `.svg` (vector source).

## 1. Required Visuals

| File | Type | Dimensions | Purpose |
|:---|:---|:---|:---|
| `sync-state-machine.svg` / `.png` | Diagram | 1600x900 | States and transitions: idle → fetching → checkpointed → saved, with a fail-closed edge. |
| `atomic-save.svg` / `.png` | Diagram | 1600x900 | Temp file → `fsync` → `os.replace`, plus the `.corrupt.bak` quarantine path. |
| `five-chaos-tests.svg` / `.png` | Diagram | 1600x900 | The five injected faults mapped to the invariant each protects. |
| `contention-timeline.png` | Chart | 1200x800 | Five-thread interleaving with the guarded composite transition highlighted. |

## 2. Style

- Palette: background `#ffffff`, ink `#1f2328`, accent `#1a7f37`, danger `#cf222e`.
- Diagram labels `<= 8` words; state names match code symbols exactly.

## 3. Accessibility

- Alt text in `publishing.md`; contrast `>= 4.5:1`.
