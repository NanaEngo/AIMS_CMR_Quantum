# AIMS Quantum Sciences Course - Installation guide

This guide provides instructions for installing the required packages for the AIMS Quantum Sciences course.

## Quick start (Context-First)

### For Students
Run this command to install the standard course environment:
```bash
pip install -r requirements-student.txt
```

### For Instructors
Run this command to install the grading tools and instructor-specific modules:
```bash
pip install -r requirements-instructor.txt
```

> **Note**: The course requires **Qiskit 2.3.0 or higher**. Ensure you install the latest version for compatibility with course materials.

## Recommended installation method

### 1. Create virtual environment
```bash
# Create virtual environment
python -m venv qml-env

# Activate environment (Linux/Mac)
source qml-env/bin/activate

# Activate environment (Windows)
qml-env\Scripts\activate
```

### 2. Upgrade pip
```bash
pip install --upgrade pip
```

### 3. Install requirements
*Note: Run your specific target requirement file (student or instructor).*
```bash
pip install -r requirements-student.txt
```

### 4. Verification command 
To ensure that the dependencies logic and paths resolved properly, always run this pre-validation quality gate:
```bash
python -c "import pennylane; import qiskit; print('✓ Dependencies installed successfully')"
```

## Troubleshooting (Systematic problem resolution)

Systematic debugging with context preservation is heavily emphasized.

### Context-preserving issue reporting
Should you encounter an issue not resolved by this guide, please provide complete context:
- Document the exact error message
- Record system state and environment details
- Detail the reproduction steps

### Common issues and resolution patterns

#### Category 1: environment and dependencies
**Issue**: Import errors or missing packages
```
Error: ModuleNotFoundError: No module named 'pennylane'
```

**Resolution workflow**
```bash
# Step 1: Context Verification
python -c "import sys; print(sys.version)"
pip list | grep -E "(pennylane|qiskit|torch)"

# Step 2: Dependency Reinstallation
pip install -r student_requirements.txt --upgrade
pip install -r requirements-instructor.txt --upgrade

# Step 3: Environment Validation
python -c "import pennylane; import qiskit; print('✓ Environment validated')"
```

**Prevention Strategy**
- Ensure you have activated your virtual environment before running the lab.
- Maintain explicit dependency versions in requirements files.

### Specific package issues

1. **JupyterLab extension issues**
   ```bash
   jupyter labextension install @jupyter-widgets/jupyterlab-manager
   ```

2. **PennyLane installation issues**
   ```bash
   pip install --upgrade pip setuptools wheel
   pip install pennylane pennylane-qiskit pennylane-lightning
   ```

## Additional resources

- [Qiskit Documentation](https://qiskit.org/documentation/)
- [PennyLane Documentation](https://pennylane.ai/)
- [Jupyter Documentation](https://jupyter.org/documentation)
- [Python Virtual Environments](https://docs.python.org/3/tutorial/venv.html)

## Version compatibility

- **Python**: 3.9 or higher
- **Recommended**: Python 3.10 or 3.11
- **Qiskit**: 2.3.0 or higher (required for course)
- **PennyLane**: 0.35.0 or higher