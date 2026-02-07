# nbgrader Quick Reference for AIMS_QML_2026

## Overview
This document provides quick instructions for using nbgrader with the course labs (Week 1, Week 2, Week 3).

## Prerequisites
```bash
pip install nbgrader
jupyter nbextension install --sys-prefix --py nbgrader
jupyter nbextension enable --sys-prefix --py nbgrader
jupyter serverextension enable --sys-prefix --py nbgrader
```

## Directory Structure
```
AIMS_QML_2026/
├── nbgrader_config.py          # Configuration file
├── source/                     # Instructor version (SOLUTIONS VISIBLE)
│   ├── Week1/
│   │   ├── Lab11...
│   │   └── Lab15...
│   └── Week2/
│       └── Lab21...
├── release/                    # Student version (SOLUTIONS REMOVED)
├── submitted/                  # Student submissions
├── autograded/                 # Autograded submissions
└── feedback/                   # Generated feedback
```

## Workflow (Example: Week 1 Lab 11)

### 1. Create Student Version
```bash
cd /home/taamangtchu/Documents/Github/AIMS_QML_2026

# 1. Place instructor notebook in source/
mkdir -p source/Week1
cp Week1/Lab11_Qiskit_Fundamentals.ipynb source/Week1/

# 2. Generate student version (removes solutions and hidden tests)
nbgrader assign Week1/Lab11_Qiskit_Fundamentals.ipynb --force

# This creates: release/Week1/Lab11_Qiskit_Fundamentals.ipynb
```

### 2. Validate Assignment
```bash
# Validate the source (instructor) version
nbgrader validate source/Week1/Lab11_Qiskit_Fundamentals.ipynb
```

### 3. Collect & Autograde
```bash
# Autograde all student submissions
nbgrader autograde Week1/Lab11_Qiskit_Fundamentals.ipynb

# This creates: autograded/student_id/Week1/...
```

### 4. Generate Feedback
```bash
# Generate HTML feedback for students
nbgrader feedback Week1/Lab11_Qiskit_Fundamentals.ipynb

# This creates: feedback/student_id/Week1/...
```

## For Students

### Submitting Assignments
1. Download the assignment from the Learning Management System (LMS).
2. Complete the challenges and quizzes.
3. **Do NOT delete cells** or change metadata.
4. Run all cells to verify your code passes visible `assert` tests.
5. Submit the completed notebook (keep filename same).

### Troubleshooting
- **"Assignment not found"**: Check `nbgrader_config.py` to ensure the assignment ID (e.g., `Week1_Lab11`) matches the database list.
- **"Cell undefined"**: You likely deleted a locked cell. Redownload the notebook and copy your code over.

## References
- [nbgrader Documentation](https://nbgrader.readthedocs.io/)
- Course configuration: `/home/taamangtchu/Documents/Github/AIMS_QML_2026/nbgrader_config.py`
