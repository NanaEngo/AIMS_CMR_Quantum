# Week 2: Machine Learning in Physical Sciences (QML)

Welcome to Week 2 of the AIMS Quantum Sciences Master's course! This module focuses on the practical implementation of **Quantum Machine Learning (QML)** algorithms using **PennyLane**.

## 📂 Laboratory Notebooks

This week consists of 5 intensive laboratory sessions:

### [Lab 21: Quantum Data Encoding](./Lab21_Quantum_Data_Encoding.ipynb)
- **Topic**: Mapping classical data into quantum states.
- **Key Concepts**: Basis Encoding, Angle Encoding, Amplitude Encoding.
- **Goal**: Understand the "Input Problem" and how to prepare states for QML.

### [Lab 21.2: VQE in Quantum Chemistry](./Lab212_VQE_Quantum_Chemistry.ipynb)
- **Topic**: Variational Quantum Eigensolver (VQE) implementation.
- **Key Concepts**: Hamiltonian construction, Ansatz design, Chemical accuracy.
- **Goal**: Find the ground state energy of Lithium Hydride (LiH).

### [Lab 22: Quantum Neural Networks (QNN)](./Lab22_Quantum_Neural_Networks.ipynb)
- **Topic**: Building and training Variational Quantum Circuits (VQC).
- **Key Concepts**: Ansatz Design, Rotation Layers, Entangling Layers, Measurement.
- **Goal**: Build and train your first Quantum Classifier.

### [Lab 23: Quantum Gradients & Training](./Lab23_Quantum_Gradients.ipynb)
- **Topic**: Optimizing quantum circuits.
- **Key Concepts**: Parameter-Shift Rule, Barren Plateaus, Quantum Natural Gradient (QNG).
- **Goal**: Learn how to train deep quantum circuits effectively and avoid vanishing gradients.

### [Lab 24: Quantum Kernels for Molecules (Bandgap Prediction)](./Lab24_Quantum_Kernels_for_Molecules.ipynb)
- **Topic**: Kernel-based learning for non-linear physical data.
- **Key Concepts**: Quantum Kernel Estimation, Support Vector Machines (QSVM), Kernel-Target Alignment (KTA).
- **Goal**: Use QML to predict material properties (Bandgap) with high accuracy.

### [Lab 25: Critical Reflection & Frontiers](./Lab25_Critical_Reflection_QML.ipynb)
- **Topic**: Assessing the limits of QML.
- **Key Concepts**: Barren Plateaus, Data Loading Bottlenecks, and the NISQ reality.
- **Goal**: Critically evaluate where QML provides a true advantage.

## 📝 Exercises, Project & Solutions

This week features a comprehensive set of practical applications:
- **Exercises: QNN Gradients & Kernels**: Matrix exponentiation, QPE, and TFIM classification.
  - [Exercises](./QNN_Gradients_Kernels_Exercises.pdf) | [Solutions](./QNN_Gradients_Kernels_Exercises_Solutions.ipynb)
- **Capstone Project**: Comparing HEA vs. HVA and Quantum Kernel SVR for bandgap prediction.
  - [Project Manual](./QNN_Gradients_Kernels_Project.pdf) | [Solution Notebook](./QNN_Gradients_Kernels_Project_Solutions.ipynb)
- **VQE & Weekend Assignments**: Deep dive into molecular simulations.
  - [VQE Solutions](./VQE_Encoding_QNN_Solutions.ipynb) | [Weekend Solutions](./VQE_Weekend_Solutions.ipynb) | [Weekend Assignment](./VQE_Weekend_Assignment.pdf)

## 👨‍🏫 Lecture Materials
- **Quantum Neural Networks & Kernels**: Theoretical slides and beamer presentation.
  - [Lecture PDF](./QNN_Gradients_Kernels_Lecture.pdf) | [Beamer Version](./QNN_Gradients_Kernels_Lecture_Beamer.pdf)

## 🛠️ Setup & Requirements

These notebooks rely on **PennyLane** and standard scientific Python libraries. To install the necessary dependencies:

```bash
pip install pennylane matplotlib scikit-learn
```

## 📚 Pedagogical Approach

Each notebook follows a structured **"Explanation → Implementation → Analysis"** pattern:

1.  **Theory**: Mathematical background (e.g., Matrix representation, Hamiltonian physics).
2.  **Implementation**: Step-by-step coding with PennyLane.
3.  **Visualization**: Plots to understand results (e.g., Decision boundaries, Loss curves).
4.  **Analysis**: Critical interpretation of outputs (e.g., "Why did the gradient vanish?").
5.  **Active Learning**: Quizzes (min. 5 per lab) and reflection prompts to test understanding.

Happy Coding! 🚀
