# Images — Article #E01

All visuals ship as both `.png` (raster for Medium/Substack) and `.svg` (vector source).

## 1. Required Visuals

| File | Type | Dimensions | Purpose |
|:---|:---|:---|:---|
| `deadlock-topology.svg` / `.png` | Diagram | 1600x900 | Parent/child process with stdout and stderr pipes; shows the undrained stderr buffer blocking the child. |
| `drain-threads.svg` / `.png` | Diagram | 1600x900 | `_drain_stdout` and `_drain_stderr` threads feeding the frame parser and `last_stderr_lines` ring buffer. |
| `pytest-two-tier.svg` / `.png` | Diagram | 1600x900 | Mocked tier vs live tier decision flow. |
| `terminal-before-after.png` | Screenshot | 1200x800 | Hang vs pass terminal captures (raw `.txt` kept alongside). |

## 2. Style

- Dark terminal background `#0d1117`, foreground `#e6edf3`, accent `#58a6ff`.
- Max 8 words per diagram label.
- No secrets or hostnames in screenshots; blur any machine-specific paths.

## 3. Accessibility

- Alt text for every `.png` in `publishing.md`.
- Contrast ratio >= 4.5:1 for text.
