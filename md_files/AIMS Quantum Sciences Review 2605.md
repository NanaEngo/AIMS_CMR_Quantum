This report provides a formal audit and a restructured proposal for the **Master’s in Quantum Science** at **AIMS-Cameroon**. The goal is to evolve the current curriculum into a modern, computation-heavy program that equips students with the skills required for the 2026 quantum landscape.

*By **Nana Engo**, Departement of Physics, Faculty of Science, University of Yaounde I*

## I. Curriculum audit: Bridging the gap

The existing curriculum offers a solid mathematical foundation but lacks a cohesive transition from fundamental theory to industrial-grade simulation.

* **Pedagogical disconnect:** There is an abrupt jump from basic one-body solutions in **Course 2** to complex many-body Density Functional Theory (DFT) in **Course 6**. This skips the essential "middle ground" of many-body physics and solid-state foundations required for modern materials science.

* **Second quantization paradox:** While introduced briefly at the end of **Course 2**, second quantization remains an abstract concept for too long. Its practical necessity for molecular Hamiltonians and Jordan-Wigner mapping isn't fully realized until **Course 8**, creating a disconnect in conceptual reinforcement.

* **Methodological obsolescence:** **Course 4** prioritizes historical "toy" algorithms (Shor, Grover) in a vacuum. In 2026, academic and industrial standards have pivoted toward **quantum utility**, focusing on hybrid classical-quantum workflows and practical error mitigation on noisy hardware.

* **Siloed intelligence:** The current split between **Course 7** (ML for materials) and **Course 8** (Quantum ML) ignores the current trend where **geometric deep learning** and **graph neural networks (GNNs)** serve as the common language for both domains.

## II. Proposed master’s structure (V2026)

This proposal respects the **AIMS intensive block model**: theoretical lectures in the morning, followed by **computing and problem solving (CPS)** sessions in the afternoon.

### Block 1: Unified quantum formalism

*Transitioning from abstract math to codeable physics.*

* **Core concepts:** Hilbert space geometry, open quantum systems (Lindblad dynamics), and the immediate introduction of second quantization as the primary language for many-body systems.
* **Visualization:** Using **QuVis** (Quantum Visualisation) modules to build physical intuition for wavefunctions and entanglement before moving to code.
* **Computing (CPS):** Numerical linear algebra using **NumPy** and simulating dissipative qubit dynamics with **QuTiP**.

### Block 2: Computational condensed matter

*A rigorous bridge between quantum mechanics and material properties.*

* **Core concepts:** Many-body Hamiltonians, Hartree-Fock, and the practical application of the Kohn-Sham equations (DFT) for periodic and non-periodic systems.
* **Computing (CPS):** High-throughput electronic structure calculations using light, open-source frameworks like **GPAW** and **PySCF**. Students will focus on molecular orbitals, binding energies, and band-structure engineering.

### Block 3: Quantum utility and hybrid algorithms

*Preparing for the NISQ (noisy intermediate-scale quantum) era.*

* **Core concepts:** The variational principle, ansatz design (hardware-efficient vs. chemistry-inspired), and practical error mitigation (Zero-noise extrapolation, Probabilistic error cancellation).
* **Computing (CPS):** Building hybrid pipelines exclusively with **PennyLane**. The focus is on implementing **VQE** and **QAOA** while using **Mitiq** for noise-resilient results on real quantum hardware.

### Block 4: Geometric AI and quantum machine learning

*Merging structural data with quantum feature spaces.*

* **Core concepts:** **Graph neural networks (GNNs)** for molecular/crystal representations and quantum kernels for high-dimensional classification.
* **Computing (CPS):** Training **Crystal Graph Neural Networks (CGCNN)** using **PyTorch Geometric** and exploring **QSVM** (quantum support vector machines) for predictive modeling.

### Block 5: Quantum engineering and secure networks

*Focusing on the physical layer and data sovereignty.*

* **Core concepts:** Physical platforms (Superconducting qubits, NV centers, trapped ions) and **device-independent QKD**.
* **Computing (CPS):** Network simulation and implementing post-quantum cryptographic protocols using **Strawberry Fields** (photonic) and specialized network simulators.

## III. Implementation: The programming stack

A modern AIMS program must emphasize software engineering over simple scripting.

| Module | Core software tools | Expected outcome |
| --- | --- | --- |
| **Quantum Physics** | **QuTiP**, **QuVis**, **NumPy** | Simulation of dissipative dynamics and visual intuition. |
| **Chemistry/Materials** | **GPAW**, **PySCF**, **ASE** | Open-source geometry optimization and band-structure. |
| **Algorithms** | **PennyLane**, **Mitiq** | Noise-resilient VQE implementation on real hardware. |
| **Machine Learning** | **PyTorch Geometric**, **DGL** | Property prediction using graph neural networks. |

## IV. Strategic rationale

This revision transforms the AIMS-Cameroon curriculum from a theoretical physics track into a **Quantum and Computational Physics** degree.

1. **Logical progression:** By placing second quantization at the start and integrating **QuVis** early, the subsequently complex chemistry and algorithm courses become mathematically and physically intuitive.

2. **Industry readiness:** Replacing "toy" problems with **utility-scale algorithms** using **PennyLane** and **Mitiq** ensures students are competitive for international PhDs and industry roles.

3. **African context:** While the core is general, the **CPS afternoon sessions** provide the flexibility to apply these tools to continental challenges—ranging from drug discovery and mineralogy to secure telecommunications—without narrowing the academic scope. 