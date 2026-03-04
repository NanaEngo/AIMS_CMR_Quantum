# Week 3: Machine Learning *for* Quantum Sciences

Welcome to **Week 3** of the AIMS Quantum Sciences Master's course! 

While Week 2 focused on *Quantum Machine Learning* (using quantum computers to learn), Week 3 flips the script: we will use **classical Machine Learning** techniques to solve hard problems in Quantum Mechanics (Many-Body Physics, Phase Transitions, and Differential Equations).

## 📂 Laboratory Notebooks

### [Lab 31: Hybrid Quantum-Classical Computing with PyTorch](./Lab31_Hybrid_Quantum_Neural_Networks.ipynb)
**"Bridging the Gap: The Best of Both Worlds"**
-   **Topic**: Integrating PennyLane QNodes into PyTorch models.
-   **Key Concepts**: 
    -   **TorchLayer**: Quantum circuits as hidden layers.
    -   **State Preparation**: Optimizing circuits for specific quantum targets.
    -   **Physics Optimization**: Ground state of the Ising Model using classical optimizers.

### [Lab 32: Neural Quantum States (NQS)](./Lab32_Neural_Quantum_States.ipynb)
**"The Variational Monte Carlo Revolution"**
-   **Topic**: Representing the Many-Body Wavefunction as a Neural Network.
-   **Key Concepts**: 
    -   **RBM Ansatz**: Restricted Boltzmann Machines as wavefunctions $\Psi(S)$.
    -   **Variational Monte Carlo (VMC)**: Sampling the Hilbert space efficiently.
    -   **Ground State Search**: Finding the ground state energy of the Transverse Field Ising Model (TFIM).

### [Lab 33: The Grand Challenge & Advanced QML](./Lab33_Capstone_And_Frontiers.ipynb)
**"From Student to Researcher"**
-   **Topic**: advanced architectures and the **Capstone Project**.
-   **Key Concepts**: 
    -   **Quantum CNN (QCNN)**: Avoiding Barren Plateaus with translationally invariant circuits.
    -   **Geometric Deep Learning**: Introduction to Equivariant Neural Networks.
-   **Capstone Paths**:
    1.  🧪 **The Quantum Chemist**: LiH Dissociation (VQE/ADAPT-VQE).
    2.  🧲 **The Condensed Matter Physicist**: XYZ Spin Chain Phase Diagram (QCNN/NQS).
    3.  💻 **The Algorithm Developer**: Benchmarking Optimizers (QNG vs Adam).

## 📝 Exercises & Solutions

A dedicated exercise set covers the advanced topics of Week 3:
- **Hybrid QNNs, NQS, & QCNNs**: Synthesize classical ML and quantum physics.
  - [Exercises](./Exercises_NQS_QCNN_Hybrid.tex) | [Solutions](./Solutions_NQS_QCNN_Hybrid.tex)

## 🛠️ Setup & Requirements

These labs use **PyTorch** and **PennyLane**. Ensure your environment is set up:

```bash
# Activate the environment
conda activate qiskit-env

# Install necessary libraries (if not already present)
pip install torch torchvision pennylane matplotlib scikit-learn tqdm
```

## 📚 Learning Goals

By the end of this week, you will understand that **Machine Learning and Quantum Physics are two sides of the same coin**. You will be able to:
1.  Use Neural Networks to solve differential equations (PINNs).
2.  Represent Quantum States with Neural Networks (NQS).
3.  Design Quantum Circuits that respect physical symmetries (QCNN).
4.  **Conduct independent research** on a complex quantum problem.

Happy Coding! 🚀
