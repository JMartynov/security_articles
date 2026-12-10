# Plan — Article E18: Fast Offline Catalogs via 32 Hex Shards, Stale-While-Revalidate, and DOM Virtualization

- **Article ID:** `E18`
- **Track & Directory:** `engineering-approaches/18-offline-catalog-hex-shards-virtualization/`
- **Target Audience:** `P3: Application Security (AppSec) Engineer` *(Secondary: `P6: SecOps / SOC & Incident Responder`)*
- **Target Length:** `~2,000 words`
- **Target Platforms:** `Substack` (primary), `Medium`, `Dev.to`, `Hacker News / Reddit`, `LinkedIn / X`
- **Source Anchors:** `JMartynov/mcp-vulnerabilities` `v1.7.79` (`src/mcp_vulnerabilities/site_builder.py`); `JMartynov/mcp-fingerprints` `v1.4.34` (`scripts/generate_web_catalog.py`, `web/app.js`, `web/sw.js`)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P3: Application Security (AppSec) Engineer` *(Secondary: `P6: SecOps / SOC & Incident Responder`)*
- **Kind of People & Stack:** AppSec engineers who need to answer "what is this package, and is it risky?" while reviewing a PR, and incident responders who need the same lookup at 02:00 with a bad network. Stack: a static site built from a catalog, a service worker, a browser with developer tools, occasionally an air-gapped laptop.
- **Working Scenario:** A reviewer mid-review opens the security catalog to check a server name. The catalog is one large JSON payload and a table with thousands of rows; the page takes seconds to become interactive, and on a flaky connection it may not load at all.
- **Active Task / Goal:** Get sub-second, offline-capable lookups over a catalog that keeps growing, without asking reviewers to install tooling.
- **Current Workflow & Day-to-Day Progress:** The catalog ships as a single blob, the client parses all of it, and the DOM renders every row. Every dataset release invalidates the whole cache.
- **Pain Points & Core Blind Spot:** Payload size and render count are treated as cosmetic performance issues, when they are really *availability* issues: the catalog is unusable exactly when the reviewer is under time pressure or offline.
- **How This Article Resolves It:** Three independent levers — (1) 32 hex shards so a client fetches only the bucket it needs (built by `build_static_site_data` / `build_site_data`, with `_process_server_batch` and `_normalize_catalog_url` keeping entries canonical, and `_select_representative_version` deciding which version represents a server); (2) a service worker (`web/sw.js`: `CACHE_NAME`, `ASSETS`, `fetchPromise`) giving stale-while-revalidate behavior; (3) DOM virtualization (`getVisibleRange`, `cardActiveVersions`, `openDrawers`, `drawerQueries`, `parseSearchQuery`, `escapeHtml`, `getSafeId` in `web/app.js`) so only visible rows exist in the document.
- **Concrete Before → After:**
  - **Before:** One JSON payload, thousands of live DOM nodes, full cache invalidation per release, no offline path.
  - **After:** Shard-scoped fetches, constant DOM node count regardless of result size, cached shell that serves instantly and revalidates in the background.

---

## 1. Core Idea & Value for Readers
Three separable optimizations that compose: shard the data at build time, cache the shell at runtime, and virtualize the render. None requires a framework, and each can be adopted alone — which makes the pattern portable to any internal registry or inventory UI.

## 2. Opening Hook (Third-Person / Hypothetical Guardrail)
> "Imagine an AppSec engineer reviewing a pull request at the end of the day. They open the internal security catalog to check one package name, and the tab sits there parsing a single large JSON document. On a train, with two bars of signal, it never finishes at all."
- **Framing Check:** Explicit hypothetical. Must NOT become "I was on a train when…". Any payload size, node count, or timing figure must come from `scenario_report.md` §4 with an `as of 2026-12-10` dataset snapshot.

## 3. Section-by-Section Outline
1. Why a single-blob catalog fails at the worst moment (size, parse cost, cache invalidation).
2. Shard 1 — 32 hex shards: choosing the key and building them (`build_static_site_data`).
3. Keeping entries canonical while sharding (`_normalize_catalog_url`, `_select_representative_version`, `_process_server_batch`).
4. Shard 2 — the service worker contract (`CACHE_NAME`, `ASSETS`, `fetchPromise`, stale-while-revalidate).
5. Shard 3 — DOM virtualization (`getVisibleRange`) and the search/drawer state that must survive it (`parseSearchQuery`, `cardActiveVersions`, `openDrawers`, `drawerQueries`).
6. Correctness traps: escaping under virtualization (`escapeHtml`), id collisions (`getSafeId`).
7. Trade-offs: shard count vs. request count, stale data windows, deep-linking to a virtualized row.
8. Takeaways / Monday-morning checklist.

## 4. Multi-Platform Formatting Pre-Check
- **Substack (primary):** Subtitle `<= 255` chars; the before/after comparison must be bullets, not a pipe table; JS snippets fenced.
- **Medium:** `render_medium.py`; avoid nested lists in the three-levers section.
- **Dev.to:** title `<= 128` chars — the full title is long, plan a shortened variant; 4 tags `^[a-z0-9]+$`.
- **HN / Reddit:** HN title `<= 80` chars; Reddit keeps tables and fenced code.
- **Social:** LinkedIn `<= 3,000` chars; X `<= 280` per post, max 2 hashtags.

## 5. GitHub Repositories & Standards to Reference
- **Source / Promoted Repos (`<= 3` mentions max):** `JMartynov/mcp-vulnerabilities`, `JMartynov/mcp-fingerprints`
- **External References:** Service Worker API (`Cache`, `FetchEvent.respondWith`), stale-while-revalidate caching guidance, `IntersectionObserver`/scroll-offset virtualization background.

## 6. Local Files in This Article Folder
- `plan.md` — This editorial plan.
- `technical_background.md` — Verified dossier: builder symbols, client symbols, cache contract.
- `scenario_report.md` — Payload/parse/render capture procedure and raw outputs.
- `lab/` — Shard inspection, virtualization node-count, and offline-emulation scripts.
- `img/` — Shard map, cache lifecycle, and render-window diagrams (`.png` + `.svg`).
- `publishing.md` — Substack-primary metadata and pre-publication checklist.
