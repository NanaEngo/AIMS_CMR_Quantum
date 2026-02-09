# Week 3: Machine Learning *for* Quantum Sciences

Welcome to **Week 3** of the AIMS Quantum Sciences Master's course! 

While Week 2 focused on *Quantum Machine Learning* (using quantum computers to learn), Week 3 flips the script: we will use **classical Machine Learning** techniques to solve hard problems in Quantum Mechanics (Many-Body Physics, Phase Transitions, and Differential Equations).

## 📂 Laboratory Notebooks

### [Lab 31: Physics-Informed Classical Machine Learning](./Lab31_Physics_Informed_ML.ipynb)
**"The Classical Swing at Quantum Problems"**
-   **Topic**: Solving the Schrödinger Equation and detecting Phase Transitions without Quantum Computers.
-   **Key Concepts**: 
    -   **Supervised Learning**: CNNs for Phase Classification (Ising Model).
    -   **Unsupervised Learning**: Autoencoders for Phase Discovery.
    -   **Physics-Informed Neural Networks (PINNs)**: Solving differential equations by embedding physics into the loss function.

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
