# Technical Background — Article #11: Anatomy of an MCP Rug Pull

Verified against `JMartynov/mcp-fingerprints` (`/Users/ivan/Project/3t.tools.intellij/mcp-fingerprints`) as of `2026-12-13`.

## Verified Implementation Facts
- **`src/mcp_fingerprints/canonicalizer.py`**:
  - `canonicalize_json(obj)` serializes JSON deterministically (`sort_keys=True, separators=(",", ":"), ensure_ascii=False`).
  - `compute_sha256(data)` returns `"sha256:<hex>"`.
  - `extract_tool_signature(tool_def)` returns a `ToolContractSignature` containing two distinct hashes:
    - **`canonical_hash`**: `compute_sha256(canonicalize_json(canonical_payload))` over `"name"`, `"outputSchema"`, and normalized `"inputSchema"` (`"type"`, sorted `"required"`, sorted `"properties"`). Top-level tool `"description"` is **excluded** from `canonical_payload`.
    - **`description_hash`**: `compute_sha256(raw_desc.strip()) if raw_desc else None` computed separately from top-level `tool_def.get("description", "")`.
- **`src/mcp_fingerprints/models.py`**:
  - `ToolContractSignature` stores `canonical_hash: str` (line 117) and `description_hash: str | None = None` (line 125).
- **`src/mcp_fingerprints/cli.py` & `snapshot_diff.py`**:
  - `mcp-fingerprints scan-configs --save-baseline` / `--compare-snapshot` (`InventoryDiffer._compare_server`) checks `toolset_canonical_hash` and per-tool hashes/descriptions.
  - `mcp-fingerprints probe --json` reports server metadata (`server_command`, `connection_successful`, `tools_count`, etc.).
