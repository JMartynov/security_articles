# Images — Article #E06

All visuals ship as **`.png` (raster, for Substack)** and **`.svg` (vector, for the repo and Dev.to)**. Every image must have descriptive alt text recorded here and repeated in the article.

---

## 1. `img/hero.png` / `img/hero.svg`

- **Dimensions:** `1600 x 900` (16:9 PNG); SVG viewBox `0 0 1600 900`.
- **Must show:** A pytest terminal window on the left with two test rows — one green (`test_parses_manifest`), one red (`test_fetches_registry`) with a short error snippet. On the right, a semi-transparent shield labelled "`network_guard` (autouse)" with a small socket icon passing through it toward a loopback cylinder labelled `127.0.0.1`, and a second socket icon being stopped at the shield edge, with a destination chip reading `192.0.2.1` and a caption "documentation-reserved".
- **Alt text:** "Diagram: an autouse pytest socket guard permitting a loopback connection while blocking a connection to a documentation-reserved address."
- **Must NOT show:** any real external hostname or IP presented as a live target.

## 2. `img/layer-diagram.png` / `img/layer-diagram.svg`

- **Dimensions:** `1400 x 800`.
- **Must show:** A vertical stack of client layers, top to bottom: `test code` → `requests` / `httpx` / vendor SDK → `urllib` → **`socket.socket.connect` (highlighted as the chokepoint)** → OS socket. A horizontal band labelled "`_blocked_connect` + `ALLOWED_HOSTS`" cutting across the highlighted row, with arrows from every layer above converging into it. On the right, a small callout listing what the guard does **not** cover (DNS resolution, `AF_UNIX`, `connect_ex` — **[RE-VERIFY this list against the source before drawing]**).
- **Alt text:** "Diagram: a stack of client libraries converging on socket.socket.connect, where a blocked-connect guard is enforced, with a side note listing egress paths it does not cover."
- **Must NOT show:** an incomplete "does not cover" list — if any item is unverified, omit the callout or mark it `[RE-VERIFY]`.

## 3. `img/probe-results.png`

- **Dimensions:** `1600 x 900` (PNG only — terminal screenshot).
- **Must show:** The verbatim `pytest -v` output of the four probe tests from `run_guard_probes.py`, with the pinned commit SHA visible in the same screenshot. Both the pass and the expected-failure lines must be legible.
- **Alt text:** "Terminal screenshot of four pytest probe results showing the socket guard blocking a reserved address, allowing loopback, catching a urllib call, and honouring the opt-out marker."
- **Must NOT show:** any test output not present in `lab/observed_outputs.md`.

## 4. `img/error-message.png`

- **Dimensions:** `1200 x 400` (PNG only).
- **Must show:** The literal exception message produced by `_blocked_connect` when a test attempts to connect to `192.0.2.1`, rendered in a monospaced font at `>= 16 px`, cropped tightly around the traceback tail so the message is readable in a Substack column.
- **Alt text:** "Close-up of the error message raised by the network guard when a test attempts to connect to a blocked address."
- **Must NOT show:** any message that differs from the verbatim capture in `observed_outputs.md` — if the prose and the screenshot disagree, the screenshot wins.

---

## Style & Accessibility Rules

- Colour palette: a single red accent for "blocked", a single green accent for "permitted", neutral grey for everything else. Pair every colour with a text label (`blocked` / `permitted`) so the diagram survives greyscale and colour-blindness.
- Minimum font size in diagrams: 14 px at native resolution; 16 px in terminal screenshots.
- Contrast: body text against background at least 4.5:1.
- Every `.png` has a matching `.svg` except `probe-results.png` and `error-message.png`, which are screenshots.
- Filenames lowercase, hyphenated, stable after publication.
