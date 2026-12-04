#!/usr/bin/env bash
set -euo pipefail

# Build clean Student vs. Instructor ZIP releases for Course 4 (AIMS-Cameroon 2027).
# Usage:
#   bash setup/make_release.sh
#   bash setup/make_release.sh --out /path/to/output_dir

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
COURSE_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
OUT_DIR="${COURSE_ROOT}/releases"

if [[ "${1:-}" == "--out" ]]; then
  if [[ -z "${2:-}" ]]; then
    echo "Error: --out requires a directory path." >&2
    exit 1
  fi
  OUT_DIR="$2"
fi

mkdir -p "${OUT_DIR}"

python3 - "${COURSE_ROOT}" "${OUT_DIR}" <<'PYEOF'
from pathlib import Path
import sys
import zipfile

course_root = Path(sys.argv[1]).resolve()
out_dir = Path(sys.argv[2]).resolve()

# Relative prefixes / files excluded from BOTH releases (build/cache noise)
ALWAYS_SKIP_NAMES = {"__pycache__", ".ipynb_checkpoints", ".pytest_cache", ".git"}
ALWAYS_SKIP_DIRS = {"releases", "usb_bundle"}
ALWAYS_SKIP_SUFFIXES = {".aux", ".log", ".out", ".nav", ".snm", ".toc", ".vrb", ".pyc"}

# Instructor-only paths excluded from AIMS_QC_2027_STUDENT.zip
STUDENT_EXCLUDED_EXACT = {
    "Tutor_Guide.md",
    "Instructor_Runsheet_15Days.md",
    "Makefile",
    "setup/make_release.sh",
    "slides/Warmup_Quizzes_Slides.tex",
    "slides/Warmup_Quizzes_Slides.pdf",
    "assessments/Daily_Quizzes_Bank.md",
    "assessments/Final_Practical_Quiz.ipynb",
    "assessments/grade_submissions.py",
    "assessments/QIS_PrePost_Tracking_Sheet.md",
    "assessments/qis_prepost_template.csv",
    "assessments/analyze_learning_gains.py",
}
STUDENT_EXCLUDED_PREFIXES = ("solutions/", "homeworks/")


def iter_clean_files(exclude_instructor: bool):
    files = []
    for p in sorted(course_root.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(course_root).as_posix()
        parts = set(p.relative_to(course_root).parts)
        if parts & ALWAYS_SKIP_NAMES:
            continue
        if p.relative_to(course_root).parts[0] in ALWAYS_SKIP_DIRS:
            continue
        if p.suffix in ALWAYS_SKIP_SUFFIXES:
            continue
        if exclude_instructor:
            if rel in STUDENT_EXCLUDED_EXACT or rel.startswith(STUDENT_EXCLUDED_PREFIXES):
                continue
        files.append((p, rel))
    return files


def write_zip(zip_path: Path, entries):
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for src, rel in entries:
            zf.write(src, arcname=f"AIMS_QC_2027/{rel}")


student_entries = iter_clean_files(exclude_instructor=True)
instructor_entries = iter_clean_files(exclude_instructor=False)

student_zip = out_dir / "AIMS_QC_2027_STUDENT.zip"
instructor_zip = out_dir / "AIMS_QC_2027_INSTRUCTOR.zip"

write_zip(student_zip, student_entries)
write_zip(instructor_zip, instructor_entries)

# Strict leak verification on student archive
with zipfile.ZipFile(student_zip, "r") as zf:
    names = zf.namelist()
    leaks = [
        n
        for n in names
        if "SOLVED" in n
        or "/solutions/" in n
        or "Daily_Quizzes_Bank" in n
        or "Warmup_Quizzes" in n
        or "Final_Practical_Quiz" in n
        or "Tutor_Guide" in n
        or "Instructor_Runsheet" in n
    ]
    if leaks:
        raise RuntimeError(f"SECURITY LEAK in student release: {leaks}")

print(f"Created student archive   : {student_zip} ({len(student_entries)} files, 0 leaks)")
print(f"Created instructor archive: {instructor_zip} ({len(instructor_entries)} files)")
PYEOF
