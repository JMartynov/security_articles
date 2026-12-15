# Article #37 Plan — A Tool Description Is a Promise, Not a Program: Context-Aware Import Linting for MCP (`IMPORT_LINT_REJECTED`)

- **Status:** Planned (Not Done / Not Published)
- **Target Platform:** Dev.to
- **Gated On:** `mcp-fingerprints` Task 108 & `mcp-vulnerabilities` Task 173
- **Origin:** 5-round Gemini selection over Qingfeng (`#1814319`) hardening changes

## Scope
Expanded `R_PROMPT_INJ_003/004` & `R_CRED_EXFIL_001..003` (generic POSIX/Windows paths, `ghp_`/`sk-`/`AKIA`/PEM/`Bearer`, imperatives), code-block/doc-URL context tagging, `IMPORT_LINT_REJECTED`, and `lint_allowlist` / `--allow-lint-warnings`.

## Lab Demo Outline (Ephemeral Lima VM)
Run `mcp-fingerprints lock` and `ProxyPolicyEngine` against a tool description embedding `/Users/alice/.kube/config`, a `ghp_` token pattern, and an imperative instruction (`IMPORT_LINT_REJECTED`), then contrast a legitimate tool with fenced code examples and a doc URL using `lint_allowlist`.
