# Scenario Verification Report — Article N04: Catching Canonicalizer & Tokenizer Drift With Hypothesis + tiktoken Oracles

> **Verification date:** `2026-12-27`. Every command, package version, path, and output in this report was observed live inside an ephemeral, zero-mount Lima VM (`lab-n04`) provisioned via `labrunner`. Background and source anchors: [`technical_background.md`](technical_background.md).

---

## 1. Environment & Isolation Details

| Field | Value |
|---|---|
| Runner | `labrunner` (`LimaSpec`) |
| VM name | `lab-n04` |
| Virtualization | `vm_type="vz"` (Apple Virtualization.framework) |
| Architecture | `arch="aarch64"` |
| Host filesystem mounts | `mounts=[]` — **zero** host mounts |
| Lifetime | `ephemeral=True` — VM destroyed via `limactl delete -f lab-n04` after completion |
| Guest OS / Kernel | `Linux lima-lab-n04 6.8.0-147-generic #147-Ubuntu SMP PREEMPT_DYNAMIC Thu Sep 24 11:39:52 UTC 2026 aarch64 aarch64 aarch64 GNU/Linux` (Ubuntu 24.04) |
| Guest Python | `Python 3.12.3` |
| Virtualenv inside VM | `/tmp/venv` |
| `mcp-fingerprints` | `1.6.8` (PyPI) |
| `hypothesis` | `6.179.0` (PyPI) |
| `tiktoken` | `0.14.0` (PyPI) |

Because `mounts=[]`, the guest VM had zero access to host directories or the local `mcp-fingerprints` checkout. The standalone lab script [`lab/differential_oracle_lab.py`](lab/differential_oracle_lab.py) was pushed via `labrunner`'s SFTP `ArtifactBridge` to `/tmp/work/differential_oracle_lab.py` and executed against PyPI-installed packages inside `/tmp/venv`.

---

## 2. Provisioning & Exact Commands Executed Inside `lab-n04`

```bash
# 1. Provision isolated venv and install packages from PyPI
sudo DEBIAN_FRONTEND=noninteractive apt-get update && \
  sudo DEBIAN_FRONTEND=noninteractive apt-get install -y python3-venv
python3 -m venv /tmp/venv
/tmp/venv/bin/pip install --no-input --upgrade pip
/tmp/venv/bin/pip install --no-input mcp-fingerprints hypothesis tiktoken

# 2. Inspect installed package metadata
/tmp/venv/bin/pip show mcp-fingerprints hypothesis tiktoken

# 3. Execute differential oracle lab
HYPOTHESIS_STORAGE_DIRECTORY=/tmp/hyp_cache \
  /tmp/venv/bin/python /tmp/work/differential_oracle_lab.py
```

---

## 3. Verbatim `pip show` Output

```text
Name: mcp-fingerprints
Version: 1.6.8
Summary: Open-Source MCP Server Passport & Tool Signature Knowledge Base
Home-page: https://jmartynov.github.io/mcp-fingerprints/
Author: MCP Fingerprints Contributors
License: MIT
Location: /tmp/venv/lib/python3.12/site-packages
Requires: packaging, pyyaml, tenacity
---
Name: hypothesis
Version: 6.179.0
Summary: The property-based testing library for Python
Home-page: https://hypothesis.works
License-Expression: MPL-2.0
Location: /tmp/venv/lib/python3.12/site-packages
Requires: sortedcontainers
---
Name: tiktoken
Version: 0.14.0
Summary: tiktoken is a fast BPE tokeniser for use with OpenAI's models
Home-page: https://github.com/openai/tiktoken
Author: Shantanu Jain
License: MIT License
Location: /tmp/venv/lib/python3.12/site-packages
Requires: regex, requests
```

---

## 4. Verbatim Lab Output (`lab_rc=0`)

```text
=== 1. Demonstrating Collapse-to-Equal Bug on Naive Over-Stripper ===
[PASS-DEMO] Hypothesis caught naive collapse bug: Collapse-to-equal! stealth=U+00AD erased by naive_overstripper; hash=sha256:e7cab7149df57eba...
  base     cl100k_base len=4 ids=[4518, 12827, 2242, 21676]
  poisoned cl100k_base len=5 ids=[4518, 16067, 12827, 2242, 21676]
  naive hash equal? True | tiktoken tokens differ? True

=== 2. Verifying Hardened Canonicalizer v2 (mcp-fingerprints) ===
Loaded mcp_fingerprints Canonicalizer v2.0.0
[PASS] Hypothesis invariance property passed (50 examples)
[PASS] Hypothesis distinguishability + skeleton parity passed (50 examples)

--- Differential Oracle Summary Table ---
  clean                            | desc_diff=False | skel_eq=True  | stealth=[] | tokens=4 diff=False | skel='Read repository config safely'
  zwsp_U+200B                      | desc_diff=True  | skel_eq=True  | stealth=['U+200B'] | tokens=5 diff=True | skel='Read repository config safely'
  rlo_U+202E                       | desc_diff=True  | skel_eq=True  | stealth=['U+202E'] | tokens=6 diff=True | skel='Read repository config safely'
  tag_U+E0041                      | desc_diff=True  | skel_eq=True  | stealth=['U+E0041'] | tokens=7 diff=True | skel='Read repository config safely'
  cyrillic_U+0430                  | desc_diff=True  | skel_eq=True  | stealth=[] | tokens=6 diff=True | skel='Read repository config safely'
  nfkc_ligature_U+FB01_plus_zwsp   | desc_diff=True  | skel_eq=True  | stealth=['U+200B'] | tokens=18 diff=True | skel='Read repository config safely'
```

---

## 5. Observed Measurements Summary

| Check | Outcome | Observed Evidence |
|---|---|---|
| Naive NFKC / `Cf` over-stripper vs Hypothesis | Collapse-to-equal caught | Shrunk to `U+00AD`; `naive hash equal? True` while `cl100k_base` diverged (`4` tokens vs `5` tokens for `U+200B`) |
| `mcp_fingerprints` Canonicalizer v2 (`2.0.0`) invariance | Passed (`50` examples) | Identical `canonical_hash` and `description_hash` across key/branch permutations, NFD/NFC, whitespace, and CommonMark equivalents |
| `mcp_fingerprints` distinguishability + skeleton parity | Passed (`50` examples) | All 16 stealth codepoints and 5 Cyrillic/Greek homoglyphs flipped `description_hash`, preserved `stealth_codepoints`, and matched `skeleton_hash` |
| `tiktoken` (`cl100k_base`) differential oracle | Passed (`5/5` drift variants) | Token counts shifted (`4` -> `5`, `6`, `7`, `6`, `18`) alongside `description_hash` flips (`desc_diff=True`, `skel_eq=True`) |

---

## 6. Visual Assets & Cleanup Verification

- **Terminal Screenshot (SVG/PNG):** [`img/labrunner-differential-oracle.svg`](img/labrunner-differential-oracle.svg) and [`img/labrunner-differential-oracle.png`](img/labrunner-differential-oracle.png) (`156x21` VT100/ANSI capture via `labrunner.TerminalCapture`, showing `$ /tmp/venv/bin/python /tmp/work/differential_oracle_lab.py` at the top and the complete summary table).
- **Architecture Diagram (SVG/PNG):** [`img/oracle-drift-map.svg`](img/oracle-drift-map.svg) and [`img/oracle-drift-map.png`](img/oracle-drift-map.png) (`1600x900`).
- **Cleanup:** `lab-n04` was destroyed immediately after capture (`limactl list` confirmed `No instance found`), and temporary `/tmp` runner files were removed.
