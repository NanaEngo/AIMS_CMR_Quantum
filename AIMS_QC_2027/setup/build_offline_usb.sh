#!/usr/bin/env bash
set -euo pipefail

# Build an offline USB deployment bundle for Course 4 (AIMS-Cameroon, Jan 2027)
# Run once on a Debian/Linux x86_64 machine with internet before January 4.
#
# IMPORTANT: run this with the same Python minor version as the student laptops
# (Python 3.12) so that compiled wheels are compatible. Pure-Python wheels are
# portable, but NumPy/Matplotlib/Lightning wheels are platform-specific.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
COURSE_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
OUT_DIR="${1:-${COURSE_ROOT}/usb_bundle}"
QUIRK_URL="${QUIRK_URL:-https://algassert.com/quirk.html}"

echo "[1/4] Creating bundle directory at: ${OUT_DIR}"
mkdir -p "${OUT_DIR}/wheelhouse"

echo "[2/4] Downloading PennyLane + NumPy + Matplotlib + JupyterLab wheels..."
echo "      Python: $(python3 --version 2>&1) | Platform: $(uname -s -m)"
python3 -m pip download --prefer-binary -r "${SCRIPT_DIR}/requirements-course4.txt" -d "${OUT_DIR}/wheelhouse/"

echo "[3/4] Downloading optional Quirk standalone HTML..."
if command -v curl >/dev/null 2>&1 && curl -fsSL "${QUIRK_URL}" -o "${OUT_DIR}/quirk.html"; then
  echo "      quirk.html downloaded from ${QUIRK_URL}"
else
  rm -f "${OUT_DIR}/quirk.html"
  echo "      WARNING: quirk.html not downloaded."
  echo "      Download it manually and place it at the USB root,"
  echo "      or use the local-server fallback in setup/Offline_Interactive_Tools.md."
fi

echo "[4/4] Copying setup/, utils/, and tests/ scripts..."
cp -r "${COURSE_ROOT}/setup" "${OUT_DIR}/"
cp -r "${COURSE_ROOT}/utils" "${OUT_DIR}/"
cp -r "${COURSE_ROOT}/tests" "${OUT_DIR}/"

echo
echo "Done! Copy ${OUT_DIR}/ onto a USB stick and run:"
echo "  bash usb_bundle/setup/install_student_debian.sh --offline /path/to/usb_bundle/wheelhouse"
echo
echo "USB checklist:"
echo "  [ ] wheelhouse/ populated"
echo "  [ ] setup/, utils/, tests/ copied"
echo "  [ ] quirk.html present (optional)"
echo "  [ ] LICENSE and upstream notices kept"
