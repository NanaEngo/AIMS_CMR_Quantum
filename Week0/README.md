# Week 0: Foundation Setup (Analysis Phase)

Welcome to Week 0 of the AIMS Quantum Sciences Master's course! This preparatory week acts as the Foundation Setup (Analysis Phase in our BMAD workflow). 

Due to the **"PennyLane-First, Strategic Qiskit"** course philosophy, this week focuses entirely on Qiskit to establish a baseline for quantum mechanics fundamentals and to provide awareness of hardware access, before we transition to differentiable quantum programming (PennyLane) in Week 1.

## 📂 Laboratory Notebooks (Context Shards)

This week consists of self-paced materials and introductory labs:

### [Lab 01: Qiskit 1-Qubit Operations](Lab01_Qiskit_1-Qubit.ipynb)
- **Topic**: Essential 1-qubit quantum mechanics using Qiskit.
- **Key Concepts**: Qubits, Bloch sphere visualization, Pauli gates, Measurement.
- **Goal**: Master the single-qubit foundations required for quantum simulation.

### [Lab 02: Qiskit 2-Qubit Operations](Lab02-Qiskit_2-Qubit.ipynb)
- **Topic**: Multi-qubit mechanics and entanglement.
- **Key Concepts**: Tensor products, CNOT gates, Bell states, Entanglement.
- **Goal**: Understand the language of multi-qubit quantum mechanics and state evolution.

## 🛠️ Setup & Dependencies

These notebooks rely on the course's designated environments and depend on Qiskit libraries. Please see [INSTALLATION.md](INSTALLATION.md) for full instructions, but generally:

```bash
# Students
pip install -r requirements-student.txt

# Instructors
pip install -r requirements-instructor.txt
```

## 📚 Learning Objectives (Weekly Context)

By the end of this week, students will have pre-loaded the necessary pedagogical context to:
1. Initialize, manipulate, and measure single and multi-qubit systems in Qiskit.
2. Visualize quantum data structures (e.g., statevectors, Bloch spheres).
3. Comprehend the physical intuition behind quantum entanglement and multi-qubit operators.

Happy Coding! 🚀
