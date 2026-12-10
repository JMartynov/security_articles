# Plan — Article E17: Two-Stage Air-Gapped Containers for Safely Inspecting Untrusted Repositories

- **Article ID:** `E17`
- **Track & Directory:** `engineering-approaches/17-two-stage-air-gapped-container-sandbox/`
- **Target Audience:** `P7: Offensive Security / AI Red Teamer` *(Secondary: `P9: Cloud / AI Gateway Infrastructure Engineer`)*
- **Target Length:** `~2,100 words`
- **Target Platforms:** `Substack` (primary), `Medium`, `Dev.to`, `Hacker News / Reddit`, `LinkedIn / X`
- **Source Anchors:** `JMartynov/mcp-vulnerabilities` `v1.7.79` (`src/mcp_vulnerabilities/sandbox/runner.py`, `src/mcp_vulnerabilities/probe/sandbox_prober.py`)

---

## Persona & Problem-Fit Card

- **Primary Persona:** `P7: Offensive Security / AI Red Teamer` *(Secondary: `P9: Cloud / AI Gateway Infrastructure Engineer`)*
- **Kind of People & Stack:** Researchers who routinely pull untrusted repositories and MCP servers into a workstation to inspect them, plus the infra engineers who host the shared runner. Stack: Docker, Linux namespaces/capabilities, `npx`/`uvx` entrypoints, canary credential files, CI runners.
- **Working Scenario:** A researcher wants to inspect a third-party MCP server repository. The obvious move is `docker run -v $PWD:/src <image> sh -c "npm ci && npm audit"` — which requires network and executes the untrusted `postinstall` on the host's kernel.
- **Active Task / Goal:** Get a defensible answer about what the repository does *this week*, without giving it the researcher's egress path or the CI runner's ambient credentials.
- **Current Workflow & Day-to-Day Progress:** Analysis is done in one container that both downloads dependencies and runs inspection binaries. The analyst assumes the container is "isolated" because it is a container.
- **Pain Points & Core Blind Spot:** Fetch and inspect are collapsed into one trust domain. A container with outbound network and default capabilities is not a sandbox boundary for code you are about to execute — it is a convenient exfiltration channel *and* a supply-chain hop for anything it downloads.
- **How This Article Resolves It:** A two-stage design: `EphemeralSandbox` separates `_stage1_fetch` (network on, untrusted code not executed) from `_stage2_inspect` (network severed, capabilities dropped), with `_build_run_command` as the single auditable place where the run command and its restrictions are composed, `_get_installed_binary` resolving the inspector binary deterministically, and `execute` sequencing the two stages. `SandboxProber` then measures how leaky a given driver actually is via `ThreatLevel`, `CanaryTokens`, `CanarySecretGuard`, `SandboxProbeVerdict`, and the two drivers `DockerSandboxDriver` / `RestrictedSubprocessDriver`.
- **Concrete Before → After:**
  - **Before:** One container, network available at inspection time, untrusted `postinstall` executed with whatever the runner had; breach is detected only if someone notices.
  - **After:** Fetch and inspect are separate, provably decoupled stages; canary-based probing yields an explicit `ThreatLevel` verdict before the analyst trusts the result.

---

## 1. Core Idea & Value for Readers
Trust boundaries should follow the *phase* of work, not the tool. Fetching is an untrusted-network operation; inspection is an untrusted-code operation. Splitting them, and then measuring the split with canaries instead of assuming it, is a reusable pattern for any "analyze code you don't trust" pipeline.

## 2. Opening Hook (Third-Person / Hypothetical Guardrail)
> "Picture a red teamer who does everything right: the untrusted repository is analyzed inside a container, not on the host. The container has network access because `npm ci` needs it, default capabilities because nobody argued otherwise, and the runner's environment variables because that is how it was always invoked. The scanner now has an egress channel and a credential."
- **Framing Check:** Framed as an explicit hypothetical ("Picture a red teamer…"). Must NOT become a first-person disclosure of a real engagement. Canary/verdict numbers must come from `scenario_report.md` §4, not from invention.

## 3. Section-by-Section Outline
1. The collapsed trust domain: why "it's in a container" is not a security argument.
2. Stage 1 — fetch: what network access buys you, and what it costs.
3. Stage 2 — inspect: severing egress and dropping capabilities without breaking the analysis.
4. `_build_run_command` as the audit choke point (`EphemeralSandbox`).
5. Proving the boundary: `SandboxProber`, `CanaryTokens`, `CanarySecretGuard`, `SandboxProbeVerdict`, `ThreatLevel`.
6. Choosing a driver: `DockerSandboxDriver` vs. `RestrictedSubprocessDriver` and when the weaker one is still defensible.
7. Trade-offs: image size, cache reuse, false "clean" verdicts, reproducibility.
8. Takeaways / Monday-morning checklist.

## 4. Multi-Platform Formatting Pre-Check
- **Substack (primary):** Subtitle `<= 255` chars; no pipe tables; Docker invocations in fenced blocks — verify flag lines survive paste.
- **Medium:** no nested lists in the stage-by-stage walkthrough; run `render_medium.py`.
- **Dev.to:** title `<= 128` chars; 4 tags, lowercase alphanumeric only.
- **HN / Reddit:** HN title `<= 80` chars; Reddit keeps fenced blocks and tables.
- **Social:** LinkedIn `<= 3,000` chars; X `<= 280` per post, max 2 hashtags.

## 5. GitHub Repositories & Standards to Reference
- **Source / Promoted Repos (`<= 3` mentions max):** `JMartynov/mcp-vulnerabilities` (primary anchor), `JMartynov/mcp-fingerprints` (only if cross-referenced)
- **External References:** Docker `--network none`, `--cap-drop`, `--read-only`, `--security-opt no-new-privileges`; Linux capabilities documentation; OWASP guidance on sandbox escape classes.

## 6. Local Files in This Article Folder
- `plan.md` — This editorial plan.
- `technical_background.md` — Verified dossier: stage symbols, driver classes, verdict types.
- `scenario_report.md` — Two-stage reproduction and canary-leak capture procedure.
- `lab/` — Stage-splitting and canary probe scripts.
- `img/` — Stage boundary and driver-selection diagrams (`.png` + `.svg`).
- `publishing.md` — Substack-primary metadata and pre-publication checklist.
