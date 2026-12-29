#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if python3 -c "import mcp_fingerprints.sbom_exporter" >/dev/null 2>&1; then
  exec python3 "${SCRIPT_DIR}/demo_toctou_and_validation.py"
fi

FP_SRC="/Users/ivan/Project/3t.tools.intellij/mcp-fingerprints/src"
VULN_SRC="/Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities/src"
VULN_PY="/Users/ivan/Project/3t.tools.intellij/mcp-vulnerabilities/.venv/bin/python"
FP_PY="/Users/ivan/Project/3t.tools.intellij/mcp-fingerprints/.venv/bin/python"

if [ -x "${VULN_PY}" ]; then
  PYTHONPATH="${FP_SRC}:${VULN_SRC}" exec "${VULN_PY}" "${SCRIPT_DIR}/demo_toctou_and_validation.py"
elif [ -x "${FP_PY}" ]; then
  PYTHONPATH="${FP_SRC}:${VULN_SRC}" exec "${FP_PY}" "${SCRIPT_DIR}/demo_toctou_and_validation.py"
fi

PYTHONPATH="${FP_SRC}:${VULN_SRC}" exec python3 "${SCRIPT_DIR}/demo_toctou_and_validation.py"
