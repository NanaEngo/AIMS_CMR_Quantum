# AIMS Quantum Sciences Course - Student Installation Guide

This guide provides instructions for installing the required packages for the AIMS Quantum Sciences course, following the **BMAD (Breakthrough Method of Agile AI Driven Development)** guidelines.

## Quick Start
Run this command to install the standard course environment from the included requirements file:
```bash
pip install -r student_requirements.txt
```

> **Note**: The course requires **Qiskit 2.3.0 or higher**. Ensure your environment matches the provided `student_requirements.txt` file versions.

---

## Step-by-Step Installation Method

### 1. Create a Dedicated Virtual Environment
It is heavily recommended to create a Python environment dedicated exclusively to this course to prevent package conflicts. We strongly recommend using [miniforge](https://github.com/conda-forge/miniforge).

```bash
# Create virtual environment
python -m venv qml-env

# Activate environment (Linux/Mac)
source qml-env/bin/activate

# Activate environment (Windows)
qml-env\Scripts\activate
```

### 2. Upgrade pip
Always ensure your package manager is up to date before installing heavily-compiled quantum libraries:
```bash
pip install --upgrade pip
```

### 3. Install Requirements
```bash
pip install -r student_requirements.txt
```

### 4. Verification Command (BMAD Protocol)
To ensure that the dependencies logic and paths resolved properly, always run this pre-validation quality gate:
```bash
python -c "import pennylane; import qiskit; print('✓ Dependencies installed successfully')"
```

---

## Troubleshooting (Systematic Problem Resolution)

If you encounter an issue not resolved by this guide, please debug systematically according to our BMAD methodology:

### Environment and Dependencies
**Issue**: Import errors or missing packages (e.g. `ModuleNotFoundError: No module named 'pennylane'`)

**BMAD Resolution Workflow:**
```bash
# Step 1: Context Verification
python -c "import sys; print(sys.version)"
pip list | grep -E "(pennylane|qiskit|torch)"

# Step 2: Dependency Reinstallation
pip install -r student_requirements.txt --upgrade

# Step 3: Environment Validation
python -c "import pennylane; import qiskit; print('✓ Environment validated')"
```

**Prevention Strategy:**
- Double-check that you have actually activated your virtual environment before launching jupyter lab.
- Ensure your terminal path contains the `student_requirements.txt` file when running the `pip install` command.

### JupyterLab Extension Issues
If interactive plots fail to render, you might need to install widgets manually:
```bash
jupyter labextension install @jupyter-widgets/jupyterlab-manager
```

### Additional Resources
- [Qiskit Documentation](https://qiskit.org/documentation/)
- [PennyLane Documentation](https://pennylane.ai/)
- [Jupyter Documentation](https://jupyter.org/documentation)
