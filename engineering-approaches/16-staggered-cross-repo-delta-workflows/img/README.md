# Images — Article E16

Each asset is authored as `.svg` and exported to `.png` at 2x. Filenames are referenced verbatim in `article.md`.

| File | Type | Purpose | Alt text |
|:---|:---|:---|:---|
| `01-cron-overlap.svg` / `.png` | Timeline | Upstream 04:00 run and downstream 05:00 run with an elongated upstream run crossing the boundary | `Timeline showing the upstream job overrunning its hour and the downstream job reading an incomplete artifact` |
| `02-event-handoff.svg` / `.png` | Sequence | Upstream completion → `upstream_fingerprints_updated` dispatch → downstream rebuild | `Sequence diagram of the repository_dispatch hand-off replacing clock ordering` |
| `03-delta-gate-decision.svg` / `.png` | Decision tree | Payload change → range hash + severity hash → publish or skip | `Decision tree where only affected-range or severity changes open the release gate` |
| `04-two-signals.svg` / `.png` | Matrix | Polling vs. hand-off vs. manual dispatch across the three workflows | `Comparison matrix of the three coordination mechanisms present in the two repositories` |

## Authoring Rules

- Monospace labels only; no decorative gradients (they muddle on Substack mobile).
- Contrast-safe for both light and dark Substack themes.
- No fabricated metrics inside diagrams — if a duration appears, it cites `scenario_report.md` §4.
- Keep each diagram to a single idea so it stays legible at width `700px`.
