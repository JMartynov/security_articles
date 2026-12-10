# Publishing — Article #E08

**Status:** `Planned`
**Primary Platform:** `Substack`
**Secondary Platforms:** `Medium`, `Dev.to`, `Hacker News / Reddit`, `LinkedIn / X`
**Track:** `engineering-approaches/08-order-independent-hashing-fuzzy-matching/`

---

## 1. Metadata

| Field | Value |
|---|---|
| Article ID | `#E08` |
| Working title | `Order-Independent Schema Hashing and Three-Layer O(1) Fuzzy Matching Across Large Catalogs` |
| Substack title | `Order-Independent Schema Hashing and Three-Layer Fuzzy Matching Across Large Catalogs` |
| Substack subtitle | `Surviving JSON key shuffling with canonical SHA-256 toolset hashing and avoiding O(N) scans via 5 inverted indices and 3-layer fuzzy matching.` |
| Subtitle length | `142` characters (limit `255`) |
| HN title (<= 80) | `Order-independent hashing and three-layer fuzzy matching at scale` (66) |
| Dev.to title (<= 128) | `Order-Independent Hashing and O(1) Fuzzy Matching Across Large Catalogs` (69) |
| Dev.to tags (<= 4, `^[a-z0-9]+$`) | `python`, `algorithms`, `performance`, `security` |
| X hashtags (<= 2) | `#Python`, `#Algorithms` |
| Canonical URL | _filled in after first publish_ |

### Frontmatter contract

`article.md` frontmatter must use the keys enforced by `scripts/publish/common.py::validate_frontmatter` — `title`, `hn_title`, `subtitle`, `devto_tags`, `x_hashtags` — as **flat** YAML (scalars, inline `[a, b]` lists, or `- item` block lists; no nested maps).

---

## 2. Substack Pre-Publication Checklist

- [ ] Subtitle `<= 255` chars (`142` as drafted).
- [ ] No Markdown pipe tables — the five-index hypothesis table and the metrics tables must be converted to bullet lists or images.
- [ ] No `<a><code>...</code></a>` constructs.
- [ ] Code blocks verified after paste: the three-serialisations worked example must not be smart-quoted (`"` → `“”` would invalidate the example readers copy).
- [ ] `O(N)` and `O(1)` rendered in code style consistently.
- [ ] The cascade is presented as an **image** (`img/F3-cascade.svg`), not ASCII art — ASCII collapses on narrow Substack mobile columns.
- [ ] No RFC 8785 conformance claim.
- [ ] No catalog-size numbers unless read from `total_packages` / `total_version_signatures` at a pinned commit.
- [ ] Repository mentions `<= 3`, drawn only from `JMartynov/mcp-fingerprints` / `JMartynov/mcp-vulnerabilities`.
- [ ] Relative links to `technical_background.md` replaced with inline prose.

## 3. Secondary Platform Notes

| Platform | Constraint | Action |
|---|---|---|
| Medium | No pipe tables, no nested lists | Stage via `scripts/publish/render_medium.py`; verify manifest |
| Dev.to | Title `<= 128`; tags lowercase alnum | Use short title above |
| HN | Title `<= 80` | Use HN title above; expect "how does this differ from JCS?" — answer in the first comment |
| Reddit | GFM tables OK | Post full body as-is |
| LinkedIn | `<= 3,000` chars | Lead with the two-invariants table, link out |
| X | `<= 280` chars/post, `<= 2` hashtags | Thread: problem → canonicalisation → index → cascade → checklist |

---

## 4. Review Log

| Date | Reviewer | Stage | Outcome |
|---|---|---|---|
| `2026-12-10` | planning | Plan scaffolded | Pending `technical_background.md` `[RE-VERIFY]` resolution |

## 5. Blockers Before Drafting

1. Resolve every `[RE-VERIFY]` item in `technical_background.md` §6 — specifically the five index key spaces, the array-ordering policy, and the cascade thresholds.
2. Execute `lab/` (Experiments A–C) and populate `lab/observed_outputs.md`.
3. Produce `img/F1`–`F3` per `img/README.md`.
4. Decide how to position against RFC 8785 without implying conformance — the HN audience will ask.
