# Images — Article E18

Authored as `.svg`, exported to `.png` at 2x. Filenames referenced verbatim in `article.md`.

| File | Type | Purpose | Alt text |
|:---|:---|:---|:---|
| `01-one-blob-vs-shards.svg` / `.png` | Comparison | Single payload parse path vs. per-bucket shard fetch | `Side-by-side comparison of one large catalog payload against 32 shard files fetched on demand` |
| `02-shard-map.svg` / `.png` | Map | The 32 buckets and how a server name maps to one | `Diagram mapping catalog entries into 32 hex shards` |
| `03-swr-lifecycle.svg` / `.png` | State | Cached shell served → background fetch → cache updated | `Stale-while-revalidate lifecycle showing immediate cached response followed by background update` |
| `04-visible-window.svg` / `.png` | Diagram | Virtualized viewport window over a long result list | `Virtualization window showing a constant number of rendered rows over a long result list` |
| `05-node-count.svg` / `.png` | Chart | Rendered node count vs. result size, on vs. off | `Chart of rendered DOM node count as the result set grows, with virtualization on and off` |

## Authoring Rules

- Diagram 05 stays a placeholder grid until `scenario_report.md` §4.4 is captured.
- Shard keys shown as prefixes only; no fabricated server names beyond generic placeholders.
- Legible at `700px`; avoid browser-chrome mockups that date quickly.
