# Images — Article E17

Authored as `.svg`, exported to `.png` at 2x. Filenames referenced verbatim in `article.md`.

| File | Type | Purpose | Alt text |
|:---|:---|:---|:---|
| `01-collapsed-trust-domain.svg` / `.png` | Component | One container holding fetch, network, and inspection together with an egress arrow | `Single-container design where fetching, network access, and code inspection share one trust domain` |
| `02-two-stage-flow.svg` / `.png` | Flow | Stage 1 fetch (network on, no execution) → hand-off → stage 2 inspect (network severed) | `Two-stage flow separating network-enabled fetching from network-severed inspection` |
| `03-run-command-choke-point.svg` / `.png` | Layered | All restriction flags composed in one function, referenced by both stages | `Layered diagram showing _build_run_command as the sole place container restrictions are composed` |
| `04-driver-verdicts.svg` / `.png` | Bar/scale | `ThreatLevel` per driver, values filled from captured probes | `Threat level comparison between the Docker driver and the restricted subprocess driver` |
| `05-canary-placement.svg` / `.png` | Diagram | Canary tokens planted outside the sandbox reach | `Placement of canary artifacts relative to the sandbox boundary` |

## Authoring Rules

- Diagram 04 stays empty of numerals until `scenario_report.md` §4.3 is captured — never pre-fill a plausible score.
- Redact canary contents in all visuals; show paths and shapes only.
- Legible at `700px`; monospace for commands and symbol names.
