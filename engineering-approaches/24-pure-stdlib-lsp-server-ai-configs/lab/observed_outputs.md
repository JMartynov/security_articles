# Observed Outputs — Article #N09 (`lab/`)

> **Recorded:** `2026-12-29` (macOS local verification against `mcp-vulnerabilities` `v1.8.40` `ca16124c`)

---

## 1. `lab/demo_framing_and_utf16.py` (Pure Python Stdlib)

Command:
```bash
python3 lab/demo_framing_and_utf16.py
```

Observed output:
```text
=== 1. Split Content-Length Stdio Framing ===
Frame bytes: 90 | Body bytes: 68 | Short read() calls: 23
Decoded intact: True
Rejected non-dict JSON []: InvalidRequestError: Payload must be a JSON object
Rejected duplicate header: ValueError: Duplicate Content-Length header

=== 2. UTF-16 Surrogate Pairs & U+2028 Line Breaks ===
LSP position for '1.0.0': line=1, character=51..56
Naive splitlines()+codepoint slice: 'able-' (WRONG)
UTF-16 _position_to_offset slice:   '1.0.0' (EXACT)
Patched line: {"mcpServers":{"🚀":{"args":["@demo/vulnerable-mcp@1.2.0"]}}}
```

---

## 2. `lab/demo_live_lsp_stdio.py` (Live `mcp-vuln lsp --stdio` Subprocess)

Command:
```bash
PATH="/Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities/.venv/bin:$PATH" \
  /Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities/.venv/bin/python \
  lab/demo_live_lsp_stdio.py
```

Observed output:
```text
1. initialize: {"textDocumentSync":{"openClose":true,"change":2,"save":{"includeText":true}},"codeActionProvider":{"codeActionKinds":["quickfix"]}}
2. didOpen diagnostic: code=GHSA-demo-0001 severity=1 range={'start': {'line': 0, 'character': 51}, 'end': {'line': 0, 'character': 77}}
3. codeAction[0]: title='Upgrade @demo/vulnerable-mcp to 1.2.0' isPreferred=True edit={'range': {'start': {'line': 0, 'character': 51}, 'end': {'line': 0, 'character': 77}}, 'newText': '@demo/vulnerable-mcp@1.2.0'}
4. didChange diagnostics after quick-fix: []
5. shutdown=None exit_code=0 stderr=''
```

---

## 3. Unit Test Suite (`tests/test_lsp_diagnostics.py`)

Command:
```bash
cd /Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities && \
  PATH="$PWD/.venv/bin:$PATH" .venv/bin/pytest tests/test_lsp_diagnostics.py -v | tail -n 15
```

Observed output:
```text
============================== 28 passed in 0.30s ==============================
```
