# Scenario Report — Article #N09 (`labrunner` Verification)

> **Executed:** `2026-12-29`  
> **Environment:** Isolated zero-mount Ubuntu `24.04.5 LTS` (`Python 3.12.3`, `aarch64`) Lima VM `lab-n09` (`LimaSpec(name="lab-n09", arch="aarch64", vm_type="vz", mounts=[], ephemeral=True)`)  
> **Package Under Test:** `mcp-vulnerabilities==1.8.40` installed directly from PyPI inside `/tmp/venv` (`mcp-vuln 1.8.40`)

---

## 1. Environment & Provisioning Commands

```bash
sudo apt-get update -qq && sudo apt-get install -y -qq python3-venv >/dev/null
python3 -m venv /tmp/venv
/tmp/venv/bin/pip install --quiet mcp-vulnerabilities==1.8.40
/tmp/venv/bin/mcp-vuln --version
```

Observed output:
```text
mcp-vuln 1.8.40
```

---

## 2. Scenario 1 — Pure-Stdlib `Content-Length` Short Reads & UTF-16 Offsets (`lab/demo_framing_and_utf16.py`)

Command executed inside `lab-n09`:
```bash
python3 /tmp/work/demo_framing_and_utf16.py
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

Screenshot: [`img/labrunner-framing-utf16.png`](img/labrunner-framing-utf16.png) ([SVG](img/labrunner-framing-utf16.svg))

---

## 3. Scenario 2 — Live `mcp-vuln lsp --stdio` Handshake, Diagnostics & Quick-Fix (`lab/demo_live_lsp_stdio.py`)

Command executed inside `lab-n09`:
```bash
PATH=/tmp/venv/bin:$PATH /tmp/venv/bin/python /tmp/work/demo_live_lsp_stdio.py
```

Observed output:
```text
1. initialize: {"textDocumentSync":{"openClose":true,"change":2,"save":{"includeText":true}},"codeActionProvider":{"codeActionKinds":["quickfix"]}}
2. didOpen diagnostic: code=GHSA-demo-0001 severity=1 range={'start': {'line': 0, 'character': 51}, 'end': {'line': 0, 'character': 77}}
3. codeAction[0]: title='Upgrade @demo/vulnerable-mcp to 1.2.0' isPreferred=True edit={'range': {'start': {'line': 0, 'character': 51}, 'end': {'line': 0, 'character': 77}}, 'newText': '@demo/vulnerable-mcp@1.2.0'}
4. didChange diagnostics after quick-fix: []
5. shutdown=None exit_code=0 stderr=''
```

Screenshot: [`img/labrunner-live-lsp-stdio.png`](img/labrunner-live-lsp-stdio.png) ([SVG](img/labrunner-live-lsp-stdio.svg))

---

## 4. Cleanup Verification

- Temporary host runner script `/tmp/run_lab_n09.py` deleted.
- Ephemeral Lima VM `lab-n09` deleted (`limactl delete -f lab-n09`); `limactl list` confirmed empty (`No instance found`).
