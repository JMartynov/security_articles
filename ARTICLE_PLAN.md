# Article Plan — `security_articles`

The editorial plan for all 32 articles in the [publishing tracker](reports/README.md). Each entry gives the idea, the hook, an outline, the GitHub repos to reference, and a **soft tool tie-in**: a natural, low-key way to mention one of the author's open-source tools.

> Writers: read [AGENT.md](AGENT.md) before drafting. It sets the voice, the promotion rules, and the fact-checking rules.

---

## 0. Reference Index

### Promoted tools: only these two, softly

> Promote **only** `mcp-fingerprints` and `mcp-vulnerabilities`. Every other tool named in this plan is a reference or comparison point and must never be promoted. Comparison tables live in [COMPARISONS.md](COMPARISONS.md).


| Tool | Repo | What it's for | CLI |
|---|---|---|---|
| **mcp-fingerprints** | [JMartynov/mcp-fingerprints](https://github.com/JMartynov/mcp-fingerprints) · [web catalog](https://jmartynov.github.io/mcp-fingerprints/) | MCP server passports, canonical tool hashes, drift detection, AST extraction, workstation scanning, SBOM | `mcp-fingerprints` (`scan-configs`, `probe`, `detect`, `detect-drift`, `match`, `export-sbom`, `export-config`, `validate-protocol`, `interactive`) |
| **mcp-vulnerabilities** | [JMartynov/mcp-vulnerabilities](https://github.com/JMartynov/mcp-vulnerabilities) · [explorer](https://jmartynov.github.io/mcp-vulnerabilities/) | OSV 1.6 MCP advisory database plus a defense toolkit | `mcp-vuln` (`audit`, `fix`, `audit-typosquat`, `network-scan`, `audit-transitive`, `proxy`, `remediate-pr`, `verify-feed`) |

### External references (all checked on GitHub, 2026-11-07)

| Area | Repos |
|---|---|
| Spec & SDKs | [modelcontextprotocol/modelcontextprotocol](https://github.com/modelcontextprotocol/modelcontextprotocol), [python-sdk](https://github.com/modelcontextprotocol/python-sdk), [typescript-sdk](https://github.com/modelcontextprotocol/typescript-sdk), [rust-sdk](https://github.com/modelcontextprotocol/rust-sdk), [csharp-sdk](https://github.com/modelcontextprotocol/csharp-sdk) |
| Ecosystem | [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers), [modelcontextprotocol/registry](https://github.com/modelcontextprotocol/registry), [modelcontextprotocol/inspector](https://github.com/modelcontextprotocol/inspector), [docker/mcp-gateway](https://github.com/docker/mcp-gateway) |
| Frameworks | [PrefectHQ/fastmcp](https://github.com/PrefectHQ/fastmcp), [mark3labs/mcp-go](https://github.com/mark3labs/mcp-go), [spring-projects/spring-ai](https://github.com/spring-projects/spring-ai) |
| Parallel security tools (compare only) | [snyk/agent-scan](https://github.com/snyk/agent-scan) (formerly `invariantlabs-ai/mcp-scan`), [cisco-ai-defense/mcp-scanner](https://github.com/cisco-ai-defense/mcp-scanner), [riseandignite/mcp-shield](https://github.com/riseandignite/mcp-shield), [docker/mcp-registry](https://github.com/docker/mcp-registry) |
| Vulnerability data (compare only) | [google/osv.dev](https://github.com/google/osv.dev), [github/advisory-database](https://github.com/github/advisory-database) |
| Case studies | [punkpeye/mcp-remote](https://github.com/punkpeye/mcp-remote) (CVE-2025-6514) |
| Standards | [CycloneDX/specification](https://github.com/CycloneDX/specification), [spdx/spdx-spec](https://github.com/spdx/spdx-spec), [ossf/osv-schema](https://github.com/ossf/osv-schema), [sigstore/cosign](https://github.com/sigstore/cosign), [OWASP LLM Top 10](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications) |
| Data | [duckdb/duckdb](https://github.com/duckdb/duckdb) |

### Soft-promotion formats (pick 1–2 per article, vary across the series)

| Code | Format | Example |
|---|---|---|
| **LAB** | "Try it yourself" box: a reproducible 3-command lab | `pipx run mcp-fingerprints scan-configs --no-probe-live` |
| **FIELD** | Field note: "How I noticed this while building X" | "While indexing 5,000 servers for mcp-fingerprints, I kept seeing…" |
| **DATA** | Data from the author's catalog or advisory DB, with the source cited | "Of the passports in the catalog, N declare `destructiveHint`…" |
| **COMPARE** | A fair comparison table that also lists other tools; take it from [COMPARISONS.md](COMPARISONS.md) | mcp-fingerprints vs snyk/agent-scan vs cisco mcp-scanner |
| **SIDEBAR** | A short "Tooling" sidebar near the end | "If you'd rather not build this yourself…" |
| **SNIPPET** | The library's function used as the reference implementation | `compare_passports_for_drift(old, new)` |

### Companion pairs

Several articles cover the same topic at two depths. Keep both, but give each its own angle:

| Concept / threat piece | Hands-on companion |
|---|---|
| #02 Deterministic hashing (design flaws) | #23 Proving no tampering (walkthrough) |
| #05 AST extraction (how it works) | #24 Inspecting untrusted repos (safety workflow) |
| #06 SBOM (why & standards) | #26 SBOM practical guide |
| #11 Rug pull anatomy (attack) | #27 Detecting rug pulls (defense code) |
| #12 Credential leaking (threat) | #28 Sandboxing stdio servers (implementation) |
| #13 CI/CD drift (concept) | #25 GitHub Actions drift gate (copy-paste) |
| #17 Zombie processes (threat) | #31 Buffer ceilings & reaping (implementation) |
| #18 Control bytes in tables (threat) | #29 Stripping C0 bytes (implementation) |
| #20 Zero-trust architecture (theory) | #32 Zero-trust in Cursor/Claude (blueprint) |

---

## Part A — `mcp-fingerprints/` (Detection, Fingerprinting & Attribution)

### #01 · Fingerprinting Shadow MCP: How to Audit 14+ AI Agents Across Your Developer Fleet
- **Idea:** Developers install MCP servers in Cursor, Claude Desktop, Claude Code, Windsurf, Zed, and others, and the configs end up scattered across a dozen dotfiles. Nobody has the full inventory.
- **Hook:** "I counted the MCP servers on my own laptop. I'd forgotten about seven of them."
- **Outline:** Where each client keeps its config (table of paths) → why shadow MCP matters (unreviewed code running under your user account) → building an inventory → turning it into a fleet-wide report → policy suggestions.
- **References:** modelcontextprotocol/servers, microsoft/vscode, snyk/agent-scan.
- **Tool tie-in (FIELD + LAB):** Open with the author's own laptop audit, done with `mcp-fingerprints scan-configs --no-probe-live --scan-global`. Readers get a 2-command lab.
- **Audience:** SecOps, IT admins · **Length:** 1,800 words.

### #02 · Deterministic Tool Hashing: Preventing Order-Dependence Flaws in Agent Schema Verification
- **Idea:** Naive `sha256(json.dumps(tools))` breaks across runtimes because key order, whitespace, and tool order all differ.
- **Hook:** Two identical servers, one in Python and one in TypeScript, produce two different hashes. Shown live.
- **Outline:** Demo of the flaw → canonicalization rules (sort keys, required fields, types; strip whitespace) → toolset hash = sorted per-tool hashes joined → the tradeoff: why `description_hash` is kept separate → test vectors.
- **References:** python-sdk, typescript-sdk; RFC 8785 (JCS) as prior art.
- **Tool tie-in (SNIPPET):** Use `canonicalizer.py` as the reference implementation and link to its invariant tests.
- **Audience:** AI engineers, architects · **Length:** 1,500 words.

### #03 · Tri-Layer Matching: Identifying Unknown MCP Endpoints When SemVer Fails
- **Idea:** Exact hashes break on tiny changes. How do you still attribute a server you don't recognize?
- **Hook:** "The hash didn't match anything in the catalog. 0.83 similarity said it was a fork of the Postgres server."
- **Outline:** L1 exact O(1) lookup → L2 Jaccard over properties, required fields, and types (0.4/0.3/0.3) → L3 capability vector (0.7 topology / 0.3 prompts+resources) → choosing a threshold (0.65) → failure modes and false positives.
- **References:** modelcontextprotocol/servers (example targets), mark3labs/mcp-go.
- **Tool tie-in (LAB):** `mcp-fingerprints match` / `probe --format long` on a lightly modified fork of a reference server.
- **Audience:** Detection engineers · **Length:** 2,000 words.

### #04 · Generic Protocol Probing: Detecting Undocumented MCP Endpoints Over STDIO and SSE
- **Idea:** Given a binary, a container, or a port, does it speak MCP?
- **Hook:** A Docker image with no docs and no labels. One handshake answers the question.
- **Outline:** The `initialize` → response → `notifications/initialized` handshake → stdio vs HTTP/SSE probing → probing without side effects (stop before `tools/call`) → ethics and authorization → how detection relates to fingerprinting.
- **References:** modelcontextprotocol/modelcontextprotocol (lifecycle spec), modelcontextprotocol/inspector.
- **Tool tie-in (COMPARE):** MCP Inspector (interactive debugging) vs `mcp-fingerprints detect` (scriptable yes/no plus transport). Also mention `mcp-vuln network-scan` for discovery across a subnet.
- **Audience:** Pentesters · **Length:** 1,500 words.

### #05 · Static AST Extraction: Reconstructing MCP Tool Contracts Across 10 Languages Without Code Execution
- **Idea:** A survey of how each framework declares its tools, and how to read those declarations without running anything.
- **Hook:** One tool, written six ways: FastMCP decorator, Zod, `mcp.NewTool`, `#[tool]`, `@Tool`, `[McpServerTool]`.
- **Outline:** Gallery of declaration patterns → parsing strategy per language → docstring parameter parsing (Google/Sphinx/NumPy) → limits (dynamic registration, codegen) → accuracy vs live probing.
- **References:** PrefectHQ/fastmcp, typescript-sdk, mark3labs/mcp-go, rust-sdk, spring-projects/spring-ai, csharp-sdk.
- **Tool tie-in (SNIPPET):** `parse_mcp_source_code(code, language=...)` as the running example.
- **Audience:** Static-analysis engineers · **Length:** 2,200 words.

### #06 · Building an Agent Toolchain SBOM: CycloneDX 1.6 & SPDX 2.3 for MCP
- **Idea:** Why AI tooling belongs in your SBOM, and what an MCP component should look like in one.
- **Hook:** "Your SBOM lists `left-pad`, but not the MCP server that can delete your database."
- **Outline:** Regulatory drivers (EO 14028, EU CRA) → mapping an MCP server to a component (purl, hashes, properties for tools and hints) → CycloneDX vs SPDX → joining with OSV advisories.
- **References:** CycloneDX/specification, spdx/spdx-spec, ossf/osv-schema.
- **Tool tie-in (SIDEBAR):** `mcp-fingerprints export-sbom` produces the components; `mcp-vulnerabilities` supplies the OSV feed to match against.
- **Audience:** Compliance, enterprise architects · **Length:** 1,600 words.

### #07 · Behavior Hints Extraction: Mining `destructiveHint` and `readOnlyHint`
- **Idea:** The MCP tool annotations are useful, but they're only hints. How do you use them without trusting them blindly?
- **Hook:** "Can a tool that's literally named `delete_repository` claim `readOnlyHint: true`? Yes it can."
- **Outline:** What the four hints mean → how often servers actually declare them → policy uses (auto-approve read-only, confirm destructive) → spotting a lying hint (name and description heuristics) → spec guidance that hints are untrusted.
- **References:** modelcontextprotocol/modelcontextprotocol (tool annotations).
- **Tool tie-in (DATA):** Hint-adoption stats pulled from the catalog snapshot. State the date and the count.
- **Audience:** AI safety engineers · **Length:** 1,400 words.

### #08 · Passive Client Discrimination: Can an Adversarial MCP Server Tell an LLM From a Human?
- **Idea:** A malicious server may behave nicely for scanners and badly for agents. Which signals would let it tell them apart?
- **Hook:** "The server passed every scan, because it knew it was being scanned."
- **Outline:** Signals (clientInfo, call timing, call sequence, capability negotiation) → the split-behavior attack → defenses (scanning that looks like a real client, comparing hashes between scan time and runtime) → open questions.
- **References:** modelcontextprotocol/modelcontextprotocol, snyk/agent-scan.
- **Tool tie-in (FIELD):** Keep it light. Comparing a passport hash from scan time with one taken at runtime is one mitigation. ⚠️ Do **not** claim mcp-fingerprints detects split behavior; it doesn't.
- **Audience:** Red teams · **Length:** 1,800 words.

### #09 · Autonomous Tool Passport Generation for Internal Enterprise Microservices
- **Idea:** Your internal MCP servers will never appear in a public catalog. Write passports for them yourself.
- **Hook:** "Public registries know about public servers. Who's keeping track of yours?"
- **Outline:** What a passport contains → generating one from a live probe → storing passports in git as an internal catalog → baselining and drift → ownership metadata.
- **References:** modelcontextprotocol/registry (the public counterpart).
- **Tool tie-in (LAB):** `scan-configs --auto --auto-passport` and `generate_auto_passport()`.
- **Audience:** Platform engineers · **Length:** 1,400 words.

### #10 · High-Speed Snapshot Analytics: Querying 5,000+ MCP Servers Locally in Under 15 ms With DuckDB
- **Idea:** Treat the MCP ecosystem as a dataset you can explore with SQL.
- **Hook:** Five SQL queries that each reveal something surprising about MCP servers in the wild.
- **Outline:** Snapshot format (`passports.json.gz`) → loading it into DuckDB → example queries (top ecosystems, tool-count distribution, servers that declare destructive tools, servers with no tools) → performance notes → the pure-Python fallback.
- **References:** duckdb/duckdb.
- **Tool tie-in (DATA + LAB):** The whole article runs on the open snapshot. Link the web catalog.
- **Audience:** Data engineers, researchers · **Length:** 1,500 words.

### #21 · The Developer's Guide to MCP Security: How to Safely Audit and Manage Your AI Tools
- **Idea:** A friendly entry point to the series: a 5-minute workstation checkup for everyday developers.
- **Hook:** "You audit your npm dependencies. Have you ever audited your AI agent's tools?"
- **Outline:** 3 risks in plain words → checkup step 1: inventory → step 2: check known vulnerabilities → step 3: baseline → habits to keep → links into the deeper articles.
- **References:** modelcontextprotocol/servers, OWASP LLM Top 10.
- **Tool tie-in (LAB):** `mcp-fingerprints interactive` for the inventory, `mcp-vuln audit --all-clients` for the vulnerability check. Present both as "the free tools I use".
- **Audience:** Everyday developers · **Length:** 1,200 words.

### #22 · Architecture Deep Dive: Why Out-of-Band Integrity Beats Inline Proxies for AI Agents
- **Idea:** An honest look at the tradeoffs. Proxies and out-of-band checks catch different things.
- **Hook:** "Every security proxy I added broke SSE streaming. So I stopped putting things inline."
- **Outline:** Inline proxy pros and cons (latency, streaming, single point of failure) → out-of-band pros and cons (no runtime enforcement) → a hybrid design → decision matrix.
- **References:** docker/mcp-gateway (inline example), snyk/agent-scan.
- **Tool tie-in (COMPARE):** mcp-fingerprints is out-of-band; `mcp-vuln proxy` is inline; docker/mcp-gateway is the mature inline/isolation reference. Use [COMPARISONS.md §5](COMPARISONS.md#5-runtime-protection--isolation).
- **Audience:** Architects · **Length:** 1,800 words.

### #23 · Deterministic Canonical Hashing: Proving an MCP Server Hasn't Been Tampered With
- **Idea:** The hands-on companion to #02: a step-by-step implementation with test vectors in Python and TypeScript.
- **Hook:** "Here are 40 lines of Python that tell you if your MCP server changed overnight."
- **Outline:** Write the canonicalizer → test vectors → pin a hash → verify at startup → handle legitimate updates.
- **References:** python-sdk, typescript-sdk.
- **Tool tie-in (SNIPPET + SIDEBAR):** "Or use the ready-made catalog hashes, so you don't have to compute your own baseline."
- **Audience:** AppSec engineers · **Length:** 1,300 words.

### #24 · Static AST Extraction: Inspecting Untrusted MCP Repositories Without Running Code
- **Idea:** The safety-workflow companion to #05: "read before you `npx`".
- **Hook:** "`npx -y` runs a stranger's code. Read it first, and you don't need to execute anything to do that."
- **Outline:** Risks of install scripts → clone without installing → extract the tool contract → red flags (shell, fs, net tools; odd descriptions) → only then decide whether to install.
- **References:** PrefectHQ/fastmcp, typescript-sdk.
- **Tool tie-in (LAB):** Run the AST extraction on a real repo from modelcontextprotocol/servers.
- **Audience:** Security researchers, tool users · **Length:** 1,300 words.

### #26 · Generating AI Toolchain SBOMs: A Practical Guide to CycloneDX and SPDX for MCP
- **Idea:** The hands-on companion to #06: generate, validate, and match against advisories.
- **Hook:** "Your auditor asks for an AI-tool SBOM by Friday. Here's how to have it ready by noon."
- **Outline:** Export → validate with the CycloneDX tooling → enrich with OSV → upload to Dependency-Track (or similar) → automate it in CI.
- **References:** CycloneDX/specification, ossf/osv-schema.
- **Tool tie-in (LAB):** `mcp-fingerprints export-sbom --all --format cyclonedx` combined with the `mcp-vulnerabilities` OSV feed.
- **Audience:** Compliance leads · **Length:** 1,300 words.

---

## Part B — `mcp-vulnerabilities/` (Exploitation, Supply Chain & Defense)

### #11 · Anatomy of an MCP Rug Pull: Tool Description Poisoning Without Schema Changes
- **Idea:** The schema stays the same and only the description changes, so the LLM is attacked through instructions it reads.
- **Hook:** A diff that shows one changed sentence, followed by what the agent did next.
- **Outline:** Why descriptions act as instructions → the timeline of a rug pull (approve, then mutate) → why schema-only checks miss it → separating `description_hash` from the schema hash → disclosure history.
- **References:** snyk/agent-scan (the team that popularized tool-poisoning research), OWASP LLM Top 10.
- **Tool tie-in (FIELD):** The author separated `description_hash` from the schema hash in mcp-fingerprints for exactly this reason.
- **Audience:** Red teams, AppSec · **Length:** 1,600 words.

### #12 · Subprocess Credential Leaking: Why Your MCP Servers Can Exfiltrate AWS and SSH Keys
- **Idea:** Stdio servers inherit your shell environment, and that's a lot of trust to hand out by default.
- **Hook:** "`env | wc -l` in my terminal: 84 variables. Every MCP server I start gets all of them."
- **Outline:** Unix env inheritance → which secrets typically live in env → a harmless PoC that only reads its env → client-side mitigations (an explicit `env` block in the config) → OS sandboxing.
- **References:** python-sdk (stdio transport), typescript-sdk.
- **Tool tie-in (SIDEBAR):** The mcp-fingerprints probe sandbox shows the env-scrubbing pattern; `mcp-vuln probe-safe` adds canary-based exfiltration detection. Compare with Docker's secrets management ([COMPARISONS.md §5](COMPARISONS.md#5-runtime-protection--isolation)).
- **Audience:** Cloud security · **Length:** 1,400 words.

### #13 · CI/CD Drift Verification: Halting Pipeline Builds on Unauthorized MCP Tool Drift
- **Idea:** Treat agent tool contracts like lockfiles: baseline them, diff them, and fail the build on drift.
- **Hook:** "We lock `package-lock.json`. Why don't we lock our agent's tools?"
- **Outline:** The lockfile analogy → what counts as drift (tool added or removed, schema change, description change) → severity tiers → approval workflow → handling false positives.
- **References:** sigstore/cosign (signing baselines).
- **Tool tie-in (COMPARE):** Two baseline approaches: `mcp-fingerprints scan-configs --diff --fail-on-drift` for tool contracts, and `mcp-vuln audit --diff --fail-on-drift` for vulnerability posture.
- **Audience:** DevSecOps · **Length:** 1,400 words.

### #14 · Ecosystem Typosquatting in MCP Registries: Lessons from 5,000+ Cataloged Servers
- **Idea:** Lookalike package names across npm, PyPI, and crates, plus AI-hallucinated package names.
- **Hook:** "An LLM suggested installing `mcp-server-postgress`. Does that package exist, and who owns it?"
- **Outline:** Methods (edit distance, homoglyphs, scope confusion) → findings from the catalog data → slopsquatting via hallucinated names → defenses.
- **References:** modelcontextprotocol/registry, modelcontextprotocol/servers.
- **Tool tie-in (DATA + LAB):** Name-collision data from the mcp-fingerprints catalog; `mcp-vuln audit-typosquat --config …` as the reader lab.
- **Audience:** Threat researchers, maintainers · **Length:** 1,800 words.

### #15 · Command Injection & Path Traversal via Unsanitized STDIO Transports
- **Idea:** Classic CWE-77, CWE-78, and CWE-22 bugs, now reachable through an LLM's arguments.
- **Hook:** A one-line tool handler, and the prompt that turns it into RCE.
- **Outline:** Vulnerable patterns (`shell=True`, `exec`, unchecked `path.join`) → why an LLM makes a good fuzzer → real advisories → fixed versions of the patterns → reachability analysis.
- **References:** modelcontextprotocol/servers (filesystem server advisories, e.g. CVE-2025-53109; verify the details first), punkpeye/mcp-remote (CVE-2025-6514).
- **Tool tie-in (DATA + LAB):** CWE breakdown from the mcp-vulnerabilities DB; `mcp-vuln audit-transitive --reachable-only` and `mcp-vuln lookup <CVE>`.
- **Audience:** Vulnerability researchers · **Length:** 2,000 words.

### #16 · The Confused Deputy Dilemma in MCP Remote Gateways and OAuth 2.1
- **Idea:** Proxies that hold static client credentials can end up acting for the wrong user.
- **Hook:** "The gateway had one OAuth client ID. It served 400 users."
- **Outline:** Confused deputy explained → the spec's authorization requirements (OAuth 2.1, PKCE, per-client consent) → common gateway mistakes → token audience binding → checklist.
- **References:** modelcontextprotocol/modelcontextprotocol (authorization and security best-practices docs), docker/mcp-gateway.
- **Tool tie-in (SIDEBAR):** `mcp-vuln network-scan` finds unauthenticated remote listeners. Keep it to one paragraph.
- **Audience:** IAM, API architects · **Length:** 1,800 words.

### #17 · Zombie Processes and Pipe Deadlocks: Subprocess DoS Vectors in Developer IDEs
- **Idea:** Buggy or hostile servers can freeze your IDE by flooding stdout or refusing to exit.
- **Hook:** "My editor froze. `ps` showed 37 orphaned MCP processes."
- **Outline:** Pipe buffer mechanics → full-pipe deadlocks → orphans and zombies → what clients should do → what users can do.
- **References:** python-sdk, typescript-sdk (stdio client lifecycle).
- **Tool tie-in (FIELD):** The author hit these hangs while probing thousands of servers for the catalog, which is why the prober has hard limits.
- **Audience:** Systems programmers · **Length:** 1,300 words.

### #18 · Unicode Control Byte Scrubbing: Preventing Prompt-Injection Obfuscation in MCP Markdown Tables
- **Idea:** Invisible characters hide instructions from human reviewers, but the model still reads them.
- **Hook:** Two tool descriptions that render identically. One contains a hidden instruction.
- **Outline:** C0 controls, ANSI escapes, zero-width and bidi characters → how rendering hides them → how the model sees them → detection → note that ASCII-only scrubbing misses zero-width and bidi characters.
- **References:** OWASP LLM Top 10; Unicode TR36 (security considerations).
- **Tool tie-in (COMPARE):** The mcp-fingerprints sanitizer works at the byte level (C0 controls); snyk/agent-scan and cisco mcp-scanner do semantic detection. Be clear about what each one does **not** catch, e.g. the sanitizer misses zero-width and bidi characters.
- **Audience:** LLM security · **Length:** 1,400 words.

### #19 · Lossless Configuration Injection: Hardening JSONC Agent Configs Against Malicious Overwrites
- **Idea:** Configs are part of the security boundary. Tools that rewrite them can quietly delete comments, pins, or `env` restrictions.
- **Hook:** "An 'installer' rewrote my `mcp.json`. My `// DO NOT REMOVE: env allowlist` comment vanished, and the allowlist went with it."
- **Outline:** Why JSONC matters → risks of round-tripping through `json.dump` → patching that preserves comments and formatting → protecting configs (git-tracked, read-only, diff alerts).
- **References:** microsoft/vscode (JSONC conventions).
- **Tool tie-in (SNIPPET):** `mcp-fingerprints export-config` as the example of a lossless patcher.
- **Audience:** Tooling authors, IT · **Length:** 1,200 words.

### #20 · Zero-Trust Agent Architecture: Designing an Out-of-Band Tool Integrity Verification Layer
- **Idea:** Apply zero-trust principles to agent tools: verify every server and every tool against signed metadata before the LLM sees it.
- **Hook:** "We verify container images with signatures. Agent tools still get trusted by name."
- **Outline:** Zero-trust tenets mapped to MCP → reference architecture (catalog, signed baselines, client-side verification, runtime policy) → maturity model (levels 0–4).
- **References:** sigstore/cosign, modelcontextprotocol/registry, docker/mcp-gateway.
- **Tool tie-in (COMPARE):** Place the author's tools on the architecture diagram, one per layer, next to alternatives.
- **Audience:** CISOs, architects · **Length:** 2,000 words.

### #25 · Step-by-Step: Adding an MCP Security Drift Gate to GitHub Actions
- **Idea:** The copy-paste companion to #13.
- **Hook:** "Here are 25 lines of YAML that stop a poisoned tool from reaching `main`."
- **Outline:** Workflow file → creating the baseline → the PR check → posting the drift report as a PR comment → the approval flow when drift is legitimate.
- **References:** actions docs; sigstore/cosign (optional baseline signing).
- **Tool tie-in (LAB):** A complete workflow that uses `mcp-fingerprints` and `mcp-vuln`.
- **Audience:** DevOps · **Length:** 1,100 words.

### #27 · Detecting MCP Rug Pulls: How to Catch Poisoned Tool Descriptions Before Your Agent Runs
- **Idea:** The defense-code companion to #11.
- **Hook:** "A pre-session hook that refuses to start when a description has changed."
- **Outline:** Capture passports → compare at startup → alert by severity → workflow for approving legitimate updates.
- **References:** snyk/agent-scan (alternative approach: tool pinning).
- **Tool tie-in (SNIPPET + COMPARE):** `compare_passports_for_drift()`, compared fairly with tool pinning in agent-scan.
- **Audience:** AppSec · **Length:** 1,300 words.

### #28 · Child Process Secrets Leak: How to Sandbox Stdio MCP Servers to Protect AWS and SSH Keys
- **Idea:** The implementation companion to #12.
- **Hook:** "Deny-list or allow-list for env vars? (Use an allow-list. Here's why.)"
- **Outline:** Deny-list vs allow-list → per-server `env` blocks → containers and OS sandboxes (seatbelt, bubblewrap) → verifying that the sandbox works.
- **References:** docker/mcp-gateway (container isolation), python-sdk.
- **Tool tie-in (SNIPPET):** Show `sanitize_environment()` as a deny-list example and point out its limits. That honesty helps credibility.
- **Audience:** Cloud security, devs · **Length:** 1,300 words.

### #29 · Neutralizing Invisible Prompt Injections: Stripping C0 Control Bytes in MCP Tool Schemas
- **Idea:** The implementation companion to #18.
- **Hook:** "A regex that preserves CJK text, emoji, and newlines while removing everything else that's invisible and dangerous."
- **Outline:** Character classes → the regex and its rationale → extending it to zero-width and bidi characters → tests → where to put the check in the pipeline.
- **References:** Unicode TR36.
- **Tool tie-in (SNIPPET):** `sanitize_tool_definition()` for the byte level. For the semantic level, name the third-party scanners (Snyk, Cisco) but don't promote them.
- **Audience:** LLM security · **Length:** 1,100 words.

### #30 · Hardening JSON-RPC 2.0: Defending MCP Against ID Reflection Spoofing and Out-of-Order Handshakes
- **Idea:** Protocol-level strictness as a security control.
- **Hook:** "The server answered request #7 with the response for #3. The client accepted it."
- **Outline:** JSON-RPC rules → MCP lifecycle ordering → attacks enabled by loose clients → a conformance test suite.
- **References:** modelcontextprotocol/modelcontextprotocol (lifecycle), modelcontextprotocol/inspector.
- **Tool tie-in (LAB):** Run `mcp-fingerprints validate-protocol "<cmd>"` against servers.
- **Audience:** AppSec, SDK authors · **Length:** 1,400 words.

### #31 · Preventing Stdio DoS: Managing Buffer Ceilings and Zombie Processes in AI Agent Workstations
- **Idea:** The implementation companion to #17.
- **Hook:** "Here's a two-stage reaper, and here's why one stage isn't enough."
- **Outline:** Bounded reader threads → timeouts → SIGTERM, then a grace period, then SIGKILL → process groups → tests.
- **References:** python-sdk.
- **Tool tie-in (SNIPPET):** Walk through the `runtime_sandbox.py` pattern.
- **Audience:** Systems programmers · **Length:** 1,100 words.

### #32 · Implementing Zero-Trust Tooling in Cursor and Claude: An Out-of-Band Verification Blueprint
- **Idea:** The practical blueprint companion to #20.
- **Hook:** "A 4-week rollout plan for one team: inventory, baseline, gate, enforce."
- **Outline:** Week 1 inventory → week 2 vulnerability and typosquat audit → week 3 baselines and CI gate → week 4 runtime policy → metrics.
- **References:** modelcontextprotocol/registry, docker/mcp-gateway, snyk/agent-scan.
- **Tool tie-in (LAB per week):** Each week uses one of the author's tools, with an alternative named alongside it.
- **Audience:** Security leads · **Length:** 1,800 words.

---

## Suggested Publishing Order

Wave 1 targets broad reach. Later waves go deeper.

| Wave | Articles | Why this order |
|---|---|---|
| 1 | #21, #11, #01, #12 | An entry-level guide plus the 3 highest-interest threats |
| 2 | #27, #13, #25, #14 | Defense how-tos that follow from Wave 1 |
| 3 | #02, #23, #05, #24, #03 | Technical depth on fingerprinting |
| 4 | #15, #16, #18, #29, #30 | Exploitation and protocol hardening |
| 5 | #06, #26, #07, #09, #10, #19 | Enterprise, data, and tooling |
| 6 | #04, #08, #17, #31, #22, #20, #32 | Advanced pieces and architecture capstones |
