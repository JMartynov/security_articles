# Images — Article E19

Authored as `.svg`, exported to `.png` at 2x. Filenames referenced verbatim in `article.md`.

| File | Type | Purpose | Alt text |
|:---|:---|:---|:---|
| `01-entangled-record.svg` / `.png` | Structure | One record holding contract fields plus risk fields | `Single record mixing immutable contract fields with fast-changing risk fields` |
| `02-layered-model.svg` / `.png` | Layered | Frozen contract layer, canonical PURL join key, mutable assessment layer | `Layered model with a frozen contract layer joined to a mutable risk layer by a canonical PURL` |
| `03-identity-normalization.svg` / `.png` | Flow | Raw package strings → `normalize_purl` → canonical key | `Normalization flow converting varied package strings into one canonical PURL identity` |
| `04-migration-path.svg` / `.png` | Timeline | Big-bang rewrite vs. sidecar-assessment split | `Comparison of a big-bang model rewrite against an incremental sidecar migration` |
| `05-digest-churn.svg` / `.png` | Chart | Changed-record count for entangled vs. separated variants | `Chart of changed record counts for the entangled and separated designs` |

## Authoring Rules

- Diagram 05 stays unlabeled until `scenario_report.md` §4.2/§4.3 are captured.
- Use the real symbol names as labels (`ToolContractSignature`, `VersionFingerprint`, `VulnerabilityCorrelator`).
- Legible at `700px`; no gradients.
