# AIMS Quantum Sciences Course - Student Installation Guide

This guide provides instructions for installing the required packages for the AIMS Quantum Sciences course.

## Quick start
Run this command to install the standard course environment from the included requirements file:
```bash
pip install -r student_requirements.txt
```

> **Note**: The course requires **Qiskit 2.3.0 or higher**. Ensure your environment matches the provided `student_requirements.txt` file versions.

---

## Step-by-step installation method

### 1. Create a dedicated virtual environment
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

### 3. Install requirements
```bash
pip install -r student_requirements.txt
```

### 4. Verification command
To ensure that the dependencies logic and paths resolved properly, always run this pre-validation quality gate:
```bash
python -c "import pennylane; import qiskit; print('✓ Dependencies installed successfully')"
```

---

## Troubleshooting

Following the systematic problem resolution method:

### Environment and dependencies
**Issue**: Import errors or missing packages (e.g. `ModuleNotFoundError: No module named 'pennylane'`)

**Resolution workflow:**
```bash
# Step 1: Context Verification
python -c "import sys; print(sys.version)"
pip list | grep -E "(pennylane|qiskit|torch)"

# Step 2: Dependency Reinstallation
pip install -r student_requirements.txt --upgrade

# Step 3: Environment Validation
python -c "import pennylane; import qiskit; print('✓ Environment validated')"
```

**Prevention strategy:**
- Double-check that you have actually activated your virtual environment before launching jupyter lab.
- Ensure your terminal path contains the `student_requirements.txt` file when running the `pip install` command.

### JupyterLab extension issues
If interactive plots fail to render, you might need to install widgets manually:
```bash
jupyter labextension install @jupyter-widgets/jupyterlab-manager
```

### Additional resources
- [Qiskit Documentation](https://qiskit.org/documentation/)
- [PennyLane Documentation](https://pennylane.ai/)
- [Jupyter Documentation](https://jupyter.org/documentation)
