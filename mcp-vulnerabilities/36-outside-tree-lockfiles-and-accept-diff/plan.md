# Article #36 Plan — Never Trust an In-Repo MCP Lockfile: Outside-Tree Baselines and Diff-Anchored Approvals (`--accept-diff`)

- **Status:** Planned (Not Done / Not Published)
- **Target Platform:** Medium
- **Gated On:** `mcp-fingerprints` Task 108 & `mcp-vulnerabilities` Task 173
- **Origin:** 5-round Gemini selection over Qingfeng (`#1814319`) hardening changes

## Scope
Outside-tree `Path.resolve()` containment (`WORKSPACE_LOCKFILE_REJECTED`), `LockedToolRecord.instruction_surface` + deterministic `unified_diff`, and `--accept-diff <sha256:...>` anti-rubber-stamp approvals.

## Lab Demo Outline (Ephemeral Lima VM)
Place `.mcp.lock.json` inside an agent workspace (including a symlink escape test) and run `enforce_lockfile=True` to trigger `WORKSPACE_LOCKFILE_REJECTED`; then mutate a tool description, inspect the `unified_diff`, reject a stale digest, and approve with `--accept-diff <sha256:...>`.
