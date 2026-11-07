# Task 1: MCP 2.0 Protocol Negotiation (`2026-07-28` + Legacy Fallback) in `JMartynov/mcp-fingerprints`

- **Target Repository:** [`JMartynov/mcp-fingerprints`](https://github.com/JMartynov/mcp-fingerprints)
- **Independence:** 100% self-contained (zero cross-repo runtime dependency).

---

## 1. Objective

Upgrade all live stdio and HTTP/SSE probing, detection, sandboxing, and protocol validation modules in `mcp-fingerprints` to negotiate **MCP 2.0 (`2026-07-28` via `server/discover`)** first, with automatic, transparent fallback to legacy **`initialize()` (`2025-11-25` / `2024-11-05`)** when probing older MCP 1.x servers.

---

## 2. Files to Modify in `JMartynov/mcp-fingerprints`

| # | File Path | Current Behavior | Required Change |
|:---:|:---|:---|:---|
| 1 | `src/mcp_fingerprints/protocol_validator.py` | Only validates 3-step `initialize` $\rightarrow$ `initialize` response $\rightarrow$ `notifications/initialized`. | Add constants `SUPPORTED_PROTOCOL_VERSIONS = ("2026-07-28", "2025-11-25", "2025-06-18", "2024-11-05")`, helper builders `build_discover_request()`, `build_initialize_request()`, `is_discover_unsupported_error()`, and update `validate_mcp_handshake()` to accept both 2-message `server/discover` (`2026-07-28`) and 3-message legacy `initialize` handshakes. |
| 2 | `src/mcp_fingerprints/detector.py` | Hard-codes `"protocolVersion": "2024-11-05"` in `detect_mcp_stdio()` (L42) and `detect_mcp_http()` (L93). | Attempt `server/discover` (`2026-07-28`) first; if response contains error code `-32601` (Method not found) or `-32602` (Invalid params), immediately send `initialize` (`2024-11-05`). Include `"protocol_version"` in the returned dict. |
| 3 | `src/mcp_fingerprints/prober.py` | Hard-codes `"protocolVersion": "2024-11-05"` in `McpStdioProber` (L176) and `McpHttpProber` (L395). | Negotiate `server/discover` (`2026-07-28`) with fallback to `initialize` (`2024-11-05`). For HTTP requests, include `"MCP-Protocol-Version": "2026-07-28"` header. Record negotiated version on `ProbeReport`. |
| 4 | `src/mcp_fingerprints/runtime_sandbox.py` | Hard-codes `"protocolVersion": "2024-11-05"` (L117). | Use the shared `build_discover_request()` $\rightarrow$ `build_initialize_request()` fallback sequence in `probe_mcp_server_stdio()`. |
| 5 | `src/mcp_fingerprints/cli.py` | `validate-protocol` (L1096) sends only `"2024-11-05"`. | Use the two-step negotiation in `validate-protocol` and display the negotiated protocol version in CLI output. |
| 6 | `tests/test_protocol_negotiation.py` *(new)* | N/A | Add unit and stdio mock tests verifying: (a) MCP 2.0 `server/discover` success, (b) fallback on `-32601` and `-32602` to `initialize`, (c) `validate_mcp_handshake()` on both modern and legacy sequences. |

---

## 3. Technical Specification & Code Contract

```python
SUPPORTED_PROTOCOL_VERSIONS: tuple[str, ...] = (
    "2026-07-28",
    "2025-11-25",
    "2025-06-18",
    "2024-11-05",
)
LATEST_PROTOCOL_VERSION = "2026-07-28"
LEGACY_PROTOCOL_VERSION = "2024-11-05"


def build_discover_request(req_id: int = 1, client_name: str = "mcp-fingerprints") -> dict[str, Any]:
    return {
        "jsonrpc": "2.0",
        "id": req_id,
        "method": "server/discover",
        "params": {
            "protocolVersion": LATEST_PROTOCOL_VERSION,
            "clientInfo": {"name": client_name, "version": "1.1.0"},
        },
    }


def build_initialize_request(
    req_id: int = 2,
    protocol_version: str = LEGACY_PROTOCOL_VERSION,
    client_name: str = "mcp-fingerprints",
) -> dict[str, Any]:
    return {
        "jsonrpc": "2.0",
        "id": req_id,
        "method": "initialize",
        "params": {
            "protocolVersion": protocol_version,
            "capabilities": {},
            "clientInfo": {"name": client_name, "version": "1.1.0"},
        },
    }


def is_discover_unsupported_error(msg: dict[str, Any]) -> bool:
    """Detect legacy MCP 1.x servers that reject server/discover with -32601 or -32602."""
    error = msg.get("error")
    if not isinstance(error, dict):
        return False
    return error.get("code") in (-32601, -32602)
```

---

## 4. Acceptance Criteria & Verification Commands

```bash
# Run new negotiation unit tests
pytest tests/test_protocol_negotiation.py -v

# Run existing protocol validator & prober suites to ensure zero regressions
pytest tests/ -k "protocol or prober or detector or sandbox" -v
```
