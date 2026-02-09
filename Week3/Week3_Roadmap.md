# Week 3: Advanced Machine Learning for Quantum Systems and Capstone

## 📅 Overview

**Week 3** represents the pinnacle of the "Machine Learning in the Physical Sciences" curriculum. Moving beyond the basics of Quantum Computing (Week 1) and Quantum Machine Learning (Week 2), this week focuses on **Machine Learning *for* Quantum Sciences** (using classical ML to solve quantum problems) and **Advanced Hybrid Architectures**.

The week concludes with the **Capstone Project**, where students synthesize their knowledge to solve a research-grade problem.

---

## 📂 Laboratory Notebooks (Dense & Comprehensive)

### 1. [Lab 31: Hybrid Quantum-Classical Computing with PyTorch](./Lab31_Hybrid_Quantum_Neural_Networks.ipynb)
**"Bridging the Gap: The Best of Both Worlds"**

This notebook explores how to integrate Quantum Computing with Deep Learning using **PyTorch** and **PennyLane**, covering four advanced topics:

-   **Part 1: State Preparation**: Optimization of quantum circuits to prepare specific quantum states (pure and mixed).
-   **Part 2: Hybrid QNNs**: Building `TorchLayer` to integrate quantum circuits as hidden layers in classical neural networks (e.g., classifying `make_moons`).
-   **Part 3: Physics Optimization**: Finding the ground state of the **Ising Model** using PyTorch optimizers.
-   **Part 4: Quantum Transfer Learning**: Fine-tuning pre-trained classical networks (ResNet) with quantum circuits for high-performance image classification.

> **Learning Outcome**: Students will master the construction of Hybrid Models, leveraging the strengths of both classical Deep Learning (feature extraction) and Quantum Computing (high-dimensional processing).

---

### 2. [Lab 32: Neural Quantum States (NQS)](./Lab32_Neural_Quantum_States.ipynb)
**"The Variational Monte Carlo Revolution"**

This notebook introduces one of the most significant modern breakthroughs: representing the many-body wavefunction $\Psi$ as a Neural Network, covering **Module 2: Neural-Network Quantum States**.

-   **Part 1: Restricted Boltzmann Machines (RBMs)**
    -   **Theory**: The Carleo-Troyer Ansatz ($\Psi(S) = \text{RBM}(S)$).
    -   **Implementation**: Building a complex-valued RBM from scratch (or using JAX/NetKet).
    -   **Visualizing**: Representing entanglement through network connections.
-   **Part 2: Variational Monte Carlo (VMC)**
    -   **Algorithm**: Sampling the Hilbert space using Markov Chain Monte Carlo (Metropolis-Hastings).
    -   **Optimization**: Minimizing the energy expectation $E = \langle \Psi | H | \Psi \rangle / \langle \Psi | \Psi \rangle$ via Stochastic Gradient Descent.
-   **Part 3: Ground State of the Transverse Field Ising Model (TFIM)**
    -   **Experiment**: Finding the ground state energy of a 1D spin chain at the critical point.
    -   **Benchmark**: Comparing NQS accuracy vs. Exact Diagonalization and VQE (from Week 2).
-   **Extension**: Mentioning Recurrent Neural Networks (RNNs) for wavefunction autoregression.

> **Learning Outcome**: Students will master the "Neural Network Quantum State" ansatz, a leading contender for solving the Many-Body Problem.

---

### 3. [Lab 33: The Grand Challenge & Advanced QML](./Lab33_Capstone_And_Frontiers.ipynb)
**"From Student to Researcher"**

This final notebook bridges the gap between coursework and the Capstone Project, introducing advanced primitives and setting the stage for independent research (Module 3 & Capstone).

-   **Part 1: Quantum Convolutional Neural Networks (QCNN)**
    -   **Theory**: The quantum analogue of CNNs (Pooling layers = Partial measurement, Convolution = Shared weights).
    -   **Application**: Detecting topological phases or error correction codes.
-   **Part 2: Geometric Deep Learning on Quantum Graphs** (Advanced)
    -   **Concept**: Learning on non-Euclidean quantum data structures.
    -   **Equivariance**: Implementing symmetry-preserving layers for graph problems.
-   **Part 3: Capstone Project Framework**
    -   **Project A: The Quantum Chemist**: VQE/VQD for a specific molecule (e.g., LiH) with error mitigation strategies.
    -   **Project B: The Condensed Matter Physicist**: Phase diagram of the XYZ model using NQS or QCNN.
    -   **Project C: The Algorithm Developer**: Implementing a new ansatz or optimization strategy (e.g., Quantum Natural Gradient with different metrics).
    -   **Deliverables**: GitHub Repo, 4-page Paper (RevTeX), 10-min Presentation.

> **Learning Outcome**: Students will transition to independent research, applying their cumulative knowledge to a structured open-ended problem.

---

## 🛠️ Pedagogical Strategy for Week 3

1.  **Density & Depth**: These notebooks are significantly longer and more mathematically rigorous than previous weeks. They serve as reliable reference material for future research.
2.  **Framework Agnosticism**: While PennyLane is used for QML, **JAX/Flax** or **PyTorch** will be introduced for the classical NQS/PINN sections, reflecting the real-world toolset of a computational physicist.
3.  **Research Focus**: Emphasis shifts from "getting the code to run" to "analyzing physical validity" and "scaling to larger systems".
4.  **Self-Learning**: Extensive pre-code theoretical grounding and post-code analysis prompts are included to support autonomous learning.

## ✅ Success Criteria

By the end of Week 3, a student is no longer just a learner but a **junior researcher** capable of:
-   Identifying when to use Classical ML vs. Quantum ML.
-   Implementing custom ansatzes for many-body physics.
-   Conducting a rigorous scientific study with benchmarks and error analysis.
-   Contributing to the "Machine Learning in Quantum Sciences" field.
