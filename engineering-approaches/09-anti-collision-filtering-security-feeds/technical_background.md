# Technical Background — Article #E09

- **Date:** `2026-12-10`
- **Source Repo:** `JMartynov/mcp-vulnerabilities`
- **Verified Anchors:** `src/mcp_vulnerabilities/filter.py`, `src/mcp_vulnerabilities/pipeline.py`
- **Verification Standard:** Every symbol below was confirmed by name in the repository. Behaviour that follows from the name but was not read line-by-line is marked `[RE-VERIFY]` and must be confirmed against source before `article.md` is drafted.

---

## 1. Scope and Provenance

This dossier covers exactly two modules. Anything outside them is out of scope and must not be asserted in the article.

- `src/mcp_vulnerabilities/filter.py` — relevance filtering for candidate advisories.
- `src/mcp_vulnerabilities/pipeline.py` — multi-feed ingestion, HTTP plumbing, version-affectance evaluation, and the pipeline result object.

The article's claim is narrow and defensible: the project ingests from multiple public advisory sources and must reject unrelated product families that share the `MCP` token before they reach the advisory store.

## 2. The Collision Problem

`MCP` is an overloaded token. The families named in the brief are:

- **Microchip `mcp2221`** — USB-to-UART/I2C bridge part number.
- **Microchip `mcp2515`** — standalone CAN controller part number.
- **Unisys ClearPath MCP** — a mainframe operating environment, published as "MCP" in Unisys bulletins.
- **McAfee `mcp`** — product-line token appearing in McAfee security bulletins.
- **TI `wilink`** — wireless module family associated with the same token in vendor errata.

`[RE-VERIFY]` The exact spelling and casing of each exclusion entry (and whether they are substrings, tokens, or regexes) lives in the implementation of `LEGACY_EXCLUSIONS`. The article must quote the real values rather than paraphrase them.

## 3. Verified Anchors

### 3.1 `src/mcp_vulnerabilities/filter.py`

- **`McpRelevanceFilter`** — the relevance gate. `[RE-VERIFY]` whether it is a plain class, a dataclass, or a Protocol implementation.
- **`McpRelevanceFilter.is_relevant`** — the single decision point the article's mechanism hinges on. The signature, return type, and whether it consumes a raw advisory dict or a normalised model are all unconfirmed.

`[RE-VERIFY]` Not yet confirmed: whether `is_relevant` is pure, whether it raises on malformed input, whether it consults `LEGACY_EXCLUSIONS` directly or via a helper, and the ordering of the exclusion check relative to any structural check.

### 3.2 `src/mcp_vulnerabilities/pipeline.py`

- **`PipelineResult`** — the result envelope. `[RE-VERIFY]` its fields; likely counters for queried, filtered, accepted, and errored advisories, but this is inference.
- **`McpVulnerabilityPipeline`** — the orchestrator.
- **`McpVulnerabilityPipeline.run`** — the entry point.
- **`McpVulnerabilityPipeline._query_osv_dev`** — query path against the OSV.dev service.
- **`McpVulnerabilityPipeline._query_osv_batch`** — batch query path against OSV.
- **`_get_nvd_headers`** — NVD request headers (API key handling `[RE-VERIFY]`).
- **`_get_github_headers`** — GitHub API request headers (token handling `[RE-VERIFY]`).
- **`_get_ssl_context`** — TLS context construction. `[RE-VERIFY]` whether it enforces certificate verification, sets a minimum TLS version, or permits a local-CA override.
- **`is_version_affected`** — version-range evaluation against a normalised version. `[RE-VERIFY]` the versioning scheme(s) supported and the semantics for prereleases.

## 4. The Two-Stage Gate (Mechanism Narrative)

The article's architecture is deliberately layered:

1. **Negative exclusions.** A named, enumerable set of known collision families. Each entry is auditable, removable, and carries an implicit reason. This stage is cheap, deterministic, and produces the "why was this dropped?" answer that on-call needs.
2. **Structural domain-relevance verification.** Rather than scoring prose similarity, inspect the advisory's own structural metadata — ecosystem, package naming, affected-range shape — to decide whether the record can plausibly describe a Model Context Protocol server.

The ordering matters: exclusions are a fast reject for a finite, known list; structural verification is the general-purpose gate that catches collisions nobody has enumerated yet.

`[RE-VERIFY]` Whether the structural stage runs inside `McpRelevanceFilter.is_relevant` or as a separate call in `McpVulnerabilityPipeline.run`. The article should not assert a call order it has not read.

## 5. The Nine-Feed Claim

The brief states the pipeline ingests nine feeds. `[RE-VERIFY]` the enumeration. Confirmed query paths suggest OSV (dev and batch) and NVD and GitHub Advisory flows, but the complete list, and which of the nine are opt-in or rate-limited, must come from source before it appears in the article.

## 6. What This Article Can and Cannot Claim

Can claim, once verified:

- There is a dedicated relevance filter module with a single decision method.
- Known hardware and mainframe collision families are excluded by explicit rule.
- The pipeline has separate query paths for OSV (single and batch) plus NVD and GitHub header handling.

Cannot claim without measurement:

- Any precision or recall figure for the filter.
- Any count of advisories rejected per day, per feed, or per family.
- Any latency number for the ingestion path.
- That the exclusion set is complete or that no genuine MCP advisory has been rejected.

All such numbers must be produced by the lab in `scenario_report.md` and labelled `as of 2026-12-10`.

## 7. Open Questions (`[RE-VERIFY]` Before Drafting)

1. Exact contents, casing, and matching semantics of `LEGACY_EXCLUSIONS`.
2. Whether `McpRelevanceFilter.is_relevant` returns a boolean, a score, or a `(bool, reason)` tuple.
3. Whether structural verification is a separate method, an inline block, or a second class.
4. The real fields on `PipelineResult` and whether rejections are counted per rule.
5. Whether rejections are logged with the rule that fired — this determines whether the article can promise attribution.
6. The full nine-feed enumeration and each feed's auth requirement.
7. `_get_ssl_context` behaviour under a corporate MITM proxy, since that is a common AppSec-environment failure mode.

## 8. Benchmark Plan (Planned Targets, Not Measured)

- **Planned:** curated corpus of ~200 real advisories, of which a known subset are genuine MCP records and the rest are the five named collision families.
- **Planned metric:** exclusion-stage rejection count per family (attribution check).
- **Planned metric:** structural-stage false-negative count against the genuine MCP subset.
- **Planned metric:** wall-clock cost of the filter stage relative to total ingestion time.
- **Planned artefact:** `lab/observed_outputs.md` with raw stdout.
- **Status:** none of the above has been run. They are targets, not results.

## 9. References

- `JMartynov/mcp-vulnerabilities` — `src/mcp_vulnerabilities/filter.py`, `src/mcp_vulnerabilities/pipeline.py`
- OSV schema (for affected-range structure)
- NVD CVE API documentation
- GitHub Advisory Database documentation

All external URLs must be re-resolved on the publication date before being cited in `article.md`.
