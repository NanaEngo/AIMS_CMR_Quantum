#!/usr/bin/env bash
set -euo pipefail

# Turnkey Debian installation script for Course 4 (AIMS-Cameroon, Jan 2027)
# Usage:
#   Online : bash setup/install_student_debian.sh
#   Offline: bash setup/install_student_debian.sh --offline /path/to/wheelhouse

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="${HOME}/aims_qc2027"
OFFLINE_DIR=""
PYTHON_BIN="${PYTHON_BIN:-python3}"

if [[ "${1:-}" == "--offline" ]]; then
  OFFLINE_DIR="${2:-}"
  if [[ -z "${OFFLINE_DIR}" || ! -d "${OFFLINE_DIR}" ]]; then
    echo "Error: provide a valid wheelhouse directory after --offline" >&2
    exit 1
  fi
fi

echo "[1/4] Checking Python version and python3-venv availability..."
if ! command -v "${PYTHON_BIN}" >/dev/null 2>&1; then
  echo "Error: ${PYTHON_BIN} not found. Install Python 3.12+ first." >&2
  exit 1
fi

PY_OK="$("${PYTHON_BIN}" -c 'import sys; print(1 if sys.version_info >= (3, 12) else 0)')"
PY_VERSION="$("${PYTHON_BIN}" -c 'import sys; print(".".join(map(str, sys.version_info[:3])))')"
if [[ "${PY_OK}" != "1" ]]; then
  cat >&2 <<EOF
Error: Python 3.12+ is required (found ${PY_VERSION} via ${PYTHON_BIN}).

Debian 13 (Python 3.13): rerun with PYTHON_BIN=python3.
Debian 12 (Python 3.11): use the micromamba environment instead:
  micromamba create -f "${SCRIPT_DIR}/environment_course4.yml" -y
  micromamba activate aims_qc2027
  python "${SCRIPT_DIR}/smoke_test.py"

Or install Python 3.12 and rerun with PYTHON_BIN=python3.12.
EOF
  exit 1
fi

if ! "${PYTHON_BIN}" -m venv --help >/dev/null 2>&1; then
  echo "python3-venv not found. Installing via apt (may prompt for sudo)..."
  sudo apt-get update && sudo apt-get install -y python3 python3-pip python3-venv
fi

echo "[2/4] Creating virtual environment in ${VENV_DIR} with ${PYTHON_BIN} (${PY_VERSION})..."
"${PYTHON_BIN}" -m venv "${VENV_DIR}"
# shellcheck source=/dev/null
source "${VENV_DIR}/bin/activate"

echo "[3/4] Installing Course 4 Python stack..."
if [[ -n "${OFFLINE_DIR}" ]]; then
  python -m pip install --no-index --find-links="${OFFLINE_DIR}" -r "${SCRIPT_DIR}/requirements_course4.txt"
else
  python -m pip install --upgrade pip
  python -m pip install -r "${SCRIPT_DIR}/requirements_course4.txt"
fi

echo "[4/4] Registering Jupyter kernel and running smoke test..."
python -m ipykernel install --user --name aims_qc2027 --display-name "AIMS QC 2027 (PennyLane)"
python "${SCRIPT_DIR}/smoke_test.py"

echo "Installation complete! Activate anytime with: source ${VENV_DIR}/bin/activate"
