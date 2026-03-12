# Week 1: Quantum Framework Foundations

Welcome to Week 1 of the AIMS Quantum Machine Learning course! This week establishes the software foundation, transitioning from the basics of circuit construction to variational quantum algorithms.

## 📂 Laboratory Notebooks

This week consists of 5 intensive laboratory sessions:

### [Lab 11: Qiskit Setup & First Circuits](./Lab11_Qiskit_Fundamentals.ipynb)
- **Topic**: The "Standard Model" of Quantum Computing.
- **Key Concepts**: Qiskit SDK, statevectors, and building multi-qubit gates.
- **Goal**: Master the essential syntax for circuit manipulation.

### [Lab 12: PennyLane Basics & Differentiable Programming](./Lab12_PennyLane_Basics.ipynb)
- **Topic**: Treated quantum circuits as functions that can be differentiated.
- **Key Concepts**: QNodes, Devices, and Parameterized Gates.
- **Goal**: Learn the foundations of differentiable quantum programming.

### [Lab 13: PennyLane Gradients & Parameter-Shift Rule](./Lab13_PennyLane_Gradients.ipynb)
- **Topic**: The Parameter-Shift Rule.
- **Key Concepts**: Analytical gradients vs. Finite differences, and PennyLane optimizers.
- **Goal**: Understand the physical mechanism behind training quantum circuits on hardware.

### [Lab 14: Hybrid Quantum-Classical Models](./Lab14_Hybrid_Models.ipynb)
- **Topic**: Quantum-Classical Integration.
- **Key Concepts**: Connecting PennyLane with classical libraries (PyTorch).
- **Goal**: Build a simple hybrid model that optimizes both classical and quantum parameters.

### [Lab 15: Framework Comparison (VQE Case Study)](./Lab15_Framework_Comparison_VQE.ipynb)
- **Topic**: Variational Quantum Eigensolver Case Study.
- **Key Concepts**: Comparing Qiskit (Primitives) vs. PennyLane for molecular simulation.
- **Goal**: Evaluate the performance and syntax of the two leading quantum frameworks.

## 📝 Exercises & Solutions

We have provided two comprehensive exercise sets to test your understanding:
1. **Basics & Gradients**: Covering Labs 12 and 13.
   - [Exercises](./Exercises_PennyLane_Basics_Gradients.pdf) | [Solutions](./Solutions_PennyLane_Basics_Gradients.pdf)
2. **Hybrid Models & VQE**: Covering Labs 14 and 15.
   - [Exercises](./Exercises_Lab14_15_PennyLane.pdf) | [Solutions](./Solutions_Lab14_15_PennyLane.pdf)

## 🛠️ Setup & Requirements

Ensure you have the environment installed:
```bash
pip install pennylane qiskit qiskit-aer matplotlib
```

Happy Coding! 🚀
