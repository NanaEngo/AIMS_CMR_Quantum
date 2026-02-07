# AIMS Quantum Sciences Course - Installation Guide

This guide provides instructions for installing the required packages for the AIMS Quantum Sciences course.

## Quick Start

### For Students
```bash
pip install -r requirements-student.txt
```

### For Instructors
```bash
pip install -r requirements-instructor.txt
```

### For All Users (Complete Installation)
```bash
pip install -r requirements.txt
```

> **Note**: The course requires **Qiskit 2.3.0 or higher**. Ensure you install the latest version for compatibility with course materials.

## Package Categories

### Core Quantum Computing
- **Qiskit**: Main quantum computing framework
- **PennyLane**: Differentiable quantum programming (primary for QML)
- **Qiskit-aer**: High-performance quantum simulator
- **Qiskit-ibm-runtime**: Access to IBM Quantum hardware

### Machine Learning & Data Science
- **NumPy, SciPy**: Numerical computing
- **Scikit-learn**: Machine learning algorithms
- **Pandas**: Data manipulation
- **Matplotlib, Plotly**: Data visualization

### Development Tools
- **Jupyter/JupyterLab**: Interactive notebooks
- **IPywidgets**: Interactive widgets in notebooks
- **nbgrader**: Grading system for assignments

## Recommended Installation Method

### 1. Create Virtual Environment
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

### 3. Install Requirements
```bash
pip install -r requirements-student.txt
```

### 4. Install Optional Packages
```bash
# For advanced visualization
pip install plotly bokeh holoviews

# For development tools
pip install black flake8 pytest
```

## Testing Your Installation

### Quick Test
```bash
python -c "
import qiskit
import pennylane as qml
import numpy as np
print('All packages imported successfully!')
print(f'Qiskit version: {qiskit.__version__}')
print(f'PennyLane version: {qml.__version__}')
# Verify Qiskit version requirement
from packaging import version
required_version = version.parse('2.3.0')
current_version = version.parse(qiskit.__version__)
if current_version >= required_version:
    print('✅ Qiskit version requirement met (2.3.0 or higher)')
else:
    print(f'❌ Qiskit version too old. Required: 2.3.0, Current: {qiskit.__version__}')
"
```

### Run a Simple Quantum Circuit
```python
import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

# Create a simple quantum circuit
qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

# Simulate it
simulator = AerSimulator()
result = simulator.run(qc, shots=1000).result()
counts = result.get_counts(qc)
print(f'Measurement results: {counts}')
```

## Troubleshooting

### Common Issues

1. **Permission Denied**
   ```bash
   pip install --user -r requirements-student.txt
   ```

2. **Virtual Environment Not Found**
   ```bash
   python3 -m venv qml-env
   ```

3. **Outdated pip**
   ```bash
   python -m pip install --upgrade pip
   ```

4. **Memory Issues**
   ```bash
   # Install packages one by one
   pip install qiskit
   pip install pennylane
   pip install numpy
   ```

### Specific Package Issues

1. **JupyterLab Extension Issues**
   ```bash
   jupyter labextension install @jupyter-widgets/jupyterlab-manager
   ```

2. **PennyLane Installation Issues**
   ```bash
   pip install --upgrade pip setuptools wheel
   pip install pennylane pennylane-qiskit pennylane-lightning
   ```

## Additional Resources

- [Qiskit Documentation](https://qiskit.org/documentation/)
- [PennyLane Documentation](https://pennylane.ai/)
- [Jupyter Documentation](https://jupyter.org/documentation)
- [Python Virtual Environments](https://docs.python.org/3/tutorial/venv.html)

## Version Compatibility

- **Python**: 3.9 or higher
- **Recommended**: Python 3.10 or 3.11
- **Qiskit**: 2.3.0 or higher (required for course)
- **PennyLane**: 0.35.0 or higher

## Support

If you encounter issues during installation:
1. Check the specific error message
2. Consult the package documentation links above
3. Search for similar issues in the package's GitHub repository
4. Contact your course instructor for assistance