# Quantum Machine Learning in the Physical Sciences - AIMS Practical Programme
## 30-Hour Course Syllabus (15 Sessions × 2 Hours)

**Course code**: QML-PHY-2025  
**Course dates**: February 23 - March 14, 2026 (3 weeks)  
**Week 1**: February 24-28, 2026  
**Week 2**: March 3-7, 2026  
**Week 3**: March 10-14, 2026  
**Lecture sessions**: 15 × 2-hour sessions (30 total hours)  
**Tutorial support**: 6-8 hours of tutor-led practical exercises  
**Target audience**: AIMS Quantum Science Stream students (7 students)  
**Prerequisites**: Basic Python programming, linear algebra, introductory quantum physics  
**Location**: AIMS Cameroon Lecture Hall (4 chalkboards: L1-R1-L2-R2 configuration)

---

## Table of contents
1. [Executive summary](#executive-summary)
2. [Course framework & strategy](#course-framework--strategy)
3. [Pedagogical approach](#pedagogical-approach)
4. [Weekly breakdown](#weekly-breakdown)
5. [Detailed session plans](#detailed-session-plans)
6. [Assessment details](#assessment-details)
7. [Resource requirements](#resource-requirements)
8. [Tutor support & responsibilities](#tutor-support--responsibilities)
9. [Emergency procedures & contingencies](#emergency-procedures--contingencies)
10. [Course evaluation & feedback](#course-evaluation--feedback)
11. [Extended learning resources](#extended-learning-resources)
12. [Appendices](#appendices)

---

## Executive summary

### Course overview
This 30-hour course provides an intensive introduction to Quantum Machine Learning (QML) with applications in the physical sciences. The course follows an active learning approach with hands-on practical sessions, combining both classical and quantum machine learning techniques to solve physics and materials science problems.

### Key information
- **Course code**: QML-PHY-2025
- **Duration**: 3 weeks (February 23 - March 14, 2026)
- **Sessions**: 15 × 2-hour sessions (30 total hours)
- **Target students**: 7 AIMS Quantum Science Stream students
- **Prerequisites**: Basic Python programming, linear algebra, introductory quantum mechanics

### Learning objectives
By the end of this course, students will be able to:
1. **Master PennyLane framework**: Set up and execute quantum circuits using PennyLane's differentiable programming paradigm as the primary QML tool
2. **Apply Qiskit strategically**: Use Qiskit for quantum chemistry (Nature) and hardware access where it provides unique advantages
3. **Implement Quantum Machine Learning (QML) algorithms**: Build variational quantum circuits, quantum neural networks, and hybrid quantum-classical models
4. **Solve physics problems with QML**: Apply quantum machine learning to phase classification, quantum control, and materials science
5. **Design end-to-end pipelines**: Create complete QML workflows from data encoding to result analysis
6. **Present and defend work**: Communicate technical results orally and in writing (AIMS Week 3 group project)
7. **Collaborate effectively**: Work in teams to solve complex quantum machine learning challenges

---

## Course framework & strategy

### Framework strategy summary

**Primary framework**: **PennyLane** (60-70% of instruction)  
**Secondary framework**: **Qiskit** (30-40% of instruction)  

| Week | PennyLane | Qiskit | Student experience |
|------|-----------|--------|-------------------|
| **Week 1** | 60% | 40% | Learn both, compare in Session 5 |
| **Week 2** | 70% | 30% | PennyLane for QML, Qiskit for chemistry |
| **Week 3** | 50% | 50% | **Student choice** for final projects |

### Rationale for PennyLane-first approach

This course adopts a **PennyLane-first pedagogical approach** based on:

1. **Learning efficiency**: PennyLane's differentiable programming paradigm is more intuitive for students with ML backgrounds, maximizing learning in the 30-hour timeframe
2. **Curriculum alignment**: PennyLane is purpose-built for QML, aligning perfectly with the course focus on hybrid quantum-classical models and variational algorithms
3. **Gentle learning curve**: The PennyLane Codebook provides 5-6 hours of interactive, self-paced tutorials ideal for beginners
4. **Hybrid model superiority**: PennyLane's seamless integration with PyTorch/TensorFlow makes it superior for the hybrid models central to this course

### Framework distribution by Week

| Week | PennyLane | Qiskit | Rationale |
|------|-----------|--------|-----------|
| Week 1 | 60% | 40% | Start with Qiskit basics (Sessions 1-2), transition to PennyLane as primary tool (Sessions 3-4), compare both (Session 5) |
| Week 2 | 70% | 30% | PennyLane dominant for QML algorithms (Sessions 9), Qiskit used for quantum chemistry (Session 10) |
| Week 3 | 50% | 50% | **Student choice** based on project needs (chemistry→Qiskit, ML→PennyLane) |

### When to use each framework

**Use PennyLane for:**
- Variational quantum algorithms (VQE, QAOA)
- Hybrid quantum-classical neural networks
- Neural Network quantum states
- Quantum Machine Learning with PyTorch/TensorFlow integration
- Rapid prototyping and experimentation

**Use Qiskit for:**
- Quantum chemistry simulations (Qiskit Nature)
- Access to IBM Quantum hardware
- Quantum kernel methods and QSVM
- Production-ready algorithm implementations
- Materials science applications

### Student outcomes

By course end, students will:
- Be proficient in **PennyLane** as their primary QML framework
- Understand when and how to leverage **Qiskit** for specific applications
- Be able to choose the right tool for their research/project needs
- Have implemented algorithms in both frameworks for comparison

**Pre-course action**: Complete PennyLane Codebook Module 1 (2-3 hours) at https://pennylane.ai/codebook

---

## Pedagogical approach

### AIMS pedagogical framework integration

#### Course delivery model
This course follows the AIMS innovative student-centered pedagogical model:
- **Active learning**: Students are participants, not passive recipients
- **24/7 learning environment**: Lecturer hosted on-campus for continuous access
- **Tutor support**: Resident tutors provide supplementary evening tutorials
- **Continuous assessment**: Weekly assignments and quizzes with immediate feedback
- **Collaborative learning**: Group work in Week 3 with peer evaluation

#### Time allocation per week
- **Week 1 & 2**: 5 sessions each (10 hours/week) + Individual assignments
- **Week 3**: 5 sessions (10 hours) + Group project + Oral defense
- **Tutorial support**: 2 hours/week of supplementary tutor-led sessions
- **Student workload**: 6-8 hours per assignment outside class time

#### Classroom management (AIMS guidelines)
- **Punctuality**: Students arrive 5 minutes before lecture start
- **Active participation**: Students expected to ask/answer questions (cultural encouragement needed)
- **Device policy**: No laptops/cell phones during lectures unless instructed
- **Board usage**: Sequence L1 → R1 → L2 → R2 (avoid bottom boards due to visibility)
- **Acoustics**: Lecturer must speak loudly (classroom acoustics not optimal)
- **Internet**: Download videos beforehand (connection sometimes unstable)
- **Breaks**: 5-10 minute break at middle of each 2-hour session

### Active learning techniques
1. **Think-Pair-Share**: For conceptual questions
2. **Live coding**: Students suggest next steps during demonstrations
3. **Peer debugging**: Students help each other troubleshoot
4. **Gallery walk**: Project presentations with peer feedback
5. **Exit tickets**: End-of-session quick assessments

### Addressing cultural considerations
1. **Question asking**: Students may be hesitant due to cultural background
   - **Strategy**: Cold-call students, create safe environment, praise questions
   - **Implementation**: Start with easier questions, build confidence

2. **Collaboration vs. copying**: Balance between teamwork and individual understanding
   - **Strategy**: Allow idea sharing, forbid solution sharing
   - **Implementation**: Oral examinations to verify understanding

3. **Heterogeneous background**: Students have varying preparation levels
   - **Strategy**: Differentiated exercises (not assignments)
   - **Implementation**: Extra problems for advanced students, refresher tutorials for others

---

## Weekly breakdown

### 📅 Week 1: Quantum framework foundation (February 24-28, 2026)
**Theme**: "Learning to walk before running - PennyLane-first approach"
**Focus**: Hands-on quantum circuit implementation with primary focus on PennyLane's differentiable programming
**Framework distribution**: 60% PennyLane, 40% Qiskit

| Session | Date | Day | Time | Topic | Framework | Type | Deliverable |
|---------|------|-----|------|-------|-----------|------|-------------|
| 1 | Feb 24 | Tue | 2 hrs | Qiskit basics - Installation & first circuits | Qiskit | Lecture/Lab | Lab 1-2 |
| 2 | Feb 25 | Wed | 2 hrs | Qiskit circuits & Hardware | Qiskit | Lecture/Lab | Lab 3 |
| 3 | Feb 26 | Thu | 2 hrs | PennyLane basics & Quantum nodes | **PennyLane** | Lecture/Lab | Lab 4-5 |
| 4 | Feb 27 | Fri | 2 hrs | Hybrid models & Data encoding | **PennyLane** | Lecture/Lab | Lab 6 |
| 5 | Feb 28 | Sat | 2 hrs | Framework comparison & VQE | Both | Lecture/Lab | Lab 7-9 |

**Pedagogical rationale**: Start with Qiskit (Sessions 1-2) for basic quantum circuit concepts and hardware access, then transition to PennyLane (Sessions 3-4) as the primary QML framework. Session 5 explicitly compares both to help students understand when to use each.

**Tutorial support**: 2 hours (evening, Wed/Fri)  
**Assignment 1 handout**: Saturday, Feb 28 at 18:00  
**Assignment 1 due**: Sunday, Mar 2 at 23:59  
**Quiz 1**: Saturday, Feb 28 (last 30-45 min of session)  

**Week 1 learning outcomes**:
- Install and configure Qiskit and PennyLane
- Build and execute basic quantum circuits
- Understand simulator vs. real hardware execution
- Create hybrid quantum-classical models
- Implement Variational Quantum Eigensolver

### 📅 Week 2: ML Applications in Physics & Materials (March 3-7, 2026)
**Theme**: "From theory to applications - PennyLane for QML"
**Focus**: Applying quantum machine learning to physical sciences with primary PennyLane implementation
**Framework distribution**: 70% PennyLane, 30% Qiskit

| Session | Date | Day | Time | Topic | Framework | Type | Deliverable |
|---------|------|-----|------|-------|-----------|------|-------------|
| 6 | Mar 3 | Tue | 2 hrs | Phase Classification & Ising Model | Classical ML | Lecture/Lab | Lab 10-12 |
| 7 | Mar 4 | Wed | 2 hrs | Unsupervised Learning for Physics | Classical ML | Lecture/Lab | Lab 13-15 |
| 8 | Mar 5 | Thu | 2 hrs | PINNs for Schrödinger Equation | Classical ML | Lecture/Lab | Lab 16-17 |
| 9 | Mar 6 | Fri | 2 hrs | Neural Network Quantum States | **PennyLane** | Lecture/Lab | Lab 19-21 |
| 10 | Mar 7 | Sat | 2 hrs | Molecular QML & Quantum Kernels | Qiskit | Lecture/Lab | Lab 22-24 |

**Pedagogical rationale**: Sessions 6-8 use classical ML frameworks (scikit-learn, PyTorch/TensorFlow) for physics applications. Session 9 introduces **Neural Network Quantum states** using PennyLane (core QML concept). Session 10 uses Qiskit for quantum chemistry (Qiskit Nature advantage).

**Tutorial support**: 2 hours (evening, Wed/Fri)  
**Assignment 2 handout**: Saturday, Mar 7 at 18:00  
**Assignment 2 due**: Sunday, Mar 9 at 23:59  
**Quiz 2**: Saturday, Mar 7 (last 30-45 min of session)  

**Week 2 learning outcomes**:
- Apply supervised/unsupervised ML to quantum phase classification
- Implement Physics-Informed Neural Networks (PINNs)
- Work with Neural Network Quantum States
- Build quantum classifiers for molecular properties
- Understand quantum kernel methods

### 📅 Week 3: Advanced topics & Final projects (March 10-14, 2026)
**Theme**: "Integration and execution - Student framework choice"
**Focus**: End-to-end QML pipelines with students choosing primary framework for projects
**Framework distribution**: 50% PennyLane, 50% Qiskit (student choice)

| Session | Date | Day | Time | Topic | Framework | Type | Deliverable |
|---------|------|-----|------|-------|-----------|------|-------------|
| 11 | Mar 10 | Tue | 2 hrs | Materials discovery pipeline | **PennyLane** | Lecture/Lab | Lab 25-27 |
| 12 | Mar 11 | Wed | 2 hrs | Project setup & data encoding | Student choice | Workshop | Project proposal |
| 13 | Mar 12 | Thu | 2 hrs | Model implementation & training | Student choice | Workshop | Working model |
| 14 | Mar 13 | Fri | 2 hrs | Evaluation & reproducibility | Student choice | Workshop | Final report |
| 15 | Mar 14 | Sat | 2 hrs | **Group presentations** | Student choice | Oral defense | Group defense |

**Pedagogical rationale**: Session 11 demonstrates materials discovery with PennyLane. Sessions 12-15 allow **student framework choice** based on project needs (chemistry/materials → Qiskit, ML/optimization → PennyLane). This empowers students and reflects real-world practice where researchers use multiple frameworks.

**Tutorial support**: 2 hours (evening, Tue/Wed)  
**Assignment 3 handout**: Wednesday, Mar 11 (latest)  
**Report due**: Saturday, Mar 14 at 23:59  
**Quiz 3**: Wednesday, Mar 11 (first 30-45 min, covering Weeks 1-2)  
**Group presentations**: Saturday, Mar 14 (all groups, 5-7 min each + Q&A)  

**Week 3 Learning outcomes**:
- Design active learning loops for materials discovery
- Execute end-to-end QML pipeline
- Collaborate effectively in teams
- Present and defend work orally
- Produce reproducible research artifacts

---

## Detailed Session plans


---

### Phase 1: Quantum framework foundation (Week 1: February 24-28, 2026)
*"Learning to walk before running - Hands-on quantum circuit implementation"*

**Week 1 Pedagogical notes**:
- **Active learning focus**: Students code along in real-time (laptops only when instructed)
- **Board strategy**: Use L1-R1 for theory, L2-R2 for code examples and circuit diagrams
- **Student engagement**: Cold-call students to explain concepts, encourage questions
- **Tutor role**: Roam classroom during labs, provide immediate debugging support
- **Quiz 1**: Saturday, Feb 28 - 45 minutes covering Sessions 1-5 material

#### Session 1: Tuesday, February 24 (2 hours) - Qiskit basics: Installation & first circuits

**Learning objectives**:
- Install Qiskit and configure quantum computing environment
- Understand quantum circuit model and Qiskit architecture
- Build and visualize first quantum circuits

**Session structure**:
- **Minutes 0-15**: Course introduction, objectives, assessment overview (L1)
- **Minutes 15-45**: Quantum circuit model recap, Qiskit components (R1)
  - *Active Learning*: Ask students to draw a 2-qubit circuit on paper
- **Minutes 45-60**: **BREAK**
- **Minutes 60-90**: Hands-on lab 1 - Environment setup (L2)
  ```bash
  # Installation commands
  pip install qiskit qiskit-aer qiskit-visualization
  # Verify installation
  python -c "import qiskit; print(qiskit.__version__)"
  ```
- **Minutes 90-120**: Hands-on lab 2 - First quantum circuits (R2)
  - Create quantum registers (2-3 qubits)
  - Apply X, H, CNOT gates
  - Measure and visualize with `plot_histogram()`
  - *Tutor support*: Help with installation issues, environment variables

**Assignment 1 preview**: Mention Thursday handout covering Sessions 1-5

**After-session support**: Evening tutorial (1 hour) for installation troubleshooting  
**Additional resources**: 
- Qiskit Machine Learning tutorials: https://qiskit-community.github.io/qiskit-machine-learning/tutorials/index.html
- PennyLane Codebook module 1: https://pennylane.ai/codebook

#### Session 2: Wednesday, February 25 (2 hours) - Qiskit: Simulators vs. Real hardware

**Learning objectives**:
- Execute circuits on different simulators (statevector, qasm)
- Understand noise models and their impact
- Submit jobs to IBM Quantum Experience

**Session structure**:
- **Minutes 0-10**: Recap of Session 1, Q&A (L1)
- **Minutes 10-40**: Simulator types and noise models (R1)
  - Statevector simulator (ideal)
  - QASM simulator (shot-based)
  - Noise models from real devices
- **Minutes 40-45**: **BREAK**
- **Minutes 45-85**: Hands-on lab 3 - Running circuits (L2)
  ```python
  # Compare statevector vs qasm
  # Add noise model
  # Submit to IBM Quantum (if available)
  ```
- **Minutes 85-120**: Results analysis and visualization (R2)
  - Fidelity calculations
  - Error mitigation discussion
  - *Active learning*: Students interpret each other's results

**After-session support**: Evening tutorial (1 hour) for IBM Quantum account setup

#### Session 3: Thursday, February 26 (2 hours) - PennyLane basics & Quantum nodes

**Learning objectives**:
- Install PennyLane and understand its differentiable programming paradigm
- Create quantum nodes (QNodes) as trainable functions
- Compute gradients of quantum circuits

**Session structure**:
- **Minutes 0-15**: Why PennyLane? Comparison with Qiskit (L1)
  - Device-agnostic approach
  - Native support for gradient support
  - Integration with ML frameworks
- **Minutes 15-45**: PennyLane architecture and QNodes (R1)
  - *Active learning*: Students predict gradient behavior
- **Minutes 45-60**: **BREAK**
- **Minutes 60-90**: Hands-on lab 4 - Installation & first QNode (L2)
  ```bash
  pip install pennylane pennylane-qiskit pennylane-lightning
  ```
- **Minutes 90-120**: Hands-on lab 5 - Parameterized circuits (R2)
  ```python
  # RX, RY, RZ gates with trainable parameters
  # Gradient computation with autograd
  # Optimization loop
  ```

**After-Session support**: Evening tutorial (1 hour) for gradient debugging  
**Additional resources**: 
- PennyLane Codebook Module 2: Quantum nodes and differentiable programming
- Qiskit-PennyLane plugin documentation: https://docs.pennylane.ai/projects/qiskit/

#### Session 4: Friday, February 27 (2 hours) - Hybrid Quantum-Classical models

**Learning objectives**:
- Integrate quantum nodes with classical neural networks
- Implement data encoding strategies (angle, amplitude)
- Build end-to-end hybrid models

**Session structure**:
- **Minutes 0-15**: Recap Sessions 1-3, Q&A (L1)
- **Minutes 15-45**: Data encoding strategies (R1)
  - Angle encoding: `RX(x, wires=0)`
  - Amplitude encoding: State preparation
  - Basis encoding: Binary to quantum
- **Minutes 45-60**: **BREAK**
- **Minutes 60-90**: Hands-on lab 6 - Hybrid models (L2)
  ```python
  # Quantum layer + classical dense layer
  # Torch/TensorFlow integration
  # Training on toy dataset
  ```
- **Minutes 90-120**: Results discussion and challenges (R2)
  - Barren plateaus
  - Gradient scaling issues
  - *Active learning*: Students propose solutions

**Assignment 1 handout**: Thursday 18:00 (covers Sessions 1-5)
- Individual work, LaTeX-typed
- Due: Sunday 23:59
- Expected effort: 6-8 hours
- Topics: Qiskit/PennyLane installation, basic circuits, hybrid model

**After-Session support**: Evening tutorial (1 hour) for assignment clarification

#### Session 5: Saturday, February 28 (2 hours) - Framework comparison & VQE

**Learning objectives**:
- Compare Qiskit and PennyLane for same algorithm
- Implement circuit optimization techniques
- Understand resource estimation

**Session structure**:
- **Minutes 0-15**: Assignment 1 Q&A, clarification (L1)
- **Minutes 15-45**: **QUIZ 1** (45 minutes) - Sessions 1-5 material (R1)
  - Short answer questions on Qiskit/PennyLane basics
  - Small coding exercise on paper
- **Minutes 45-60**: **BREAK**
- **Minutes 60-90**: Hands-on lab 7-8 - VQE comparison (L2)
  ```python
  # Same VQE problem in both frameworks
  # Compare performance metrics
  ```
- **Minutes 90-120**: Circuit optimization and best practices (R2)
  - Qiskit transpilation
  - Manual optimization strategies
  - Resource estimation

**Quiz 1 details**:
- Duration: 45 minutes
- Format: Mix of theory and small coding problems
- Individual assessment, no collaboration
- Provides quick feedback on understanding

**Weekend**: Students work on Assignment 1 (6-8 hours expected)

---

---

### Phase 2: Machine Learning in fundamental Physics (Week 2: March 3-7, 2026)
*"Applying classical ML to quantum problems"*

**Week 2 pedagogical notes**:
- **Increasing complexity**: Move from supervised to unsupervised to physics-informed methods
- **Board strategy**: Use L1 for theory, R1 for ML concepts, L2-R2 for code and visualizations
- **Active learning**: Students work in pairs for labs 13-15 (unsupervised learning)
- **Tutor role**: Lead evening tutorials on ML fundamentals for students needing refreshers
- **Quiz 2**: Friday session - 45 minutes covering Sessions 6-10 material

#### Session 6: Tuesday, March 3 (2 hours) - Phase classification with supervised learning

**Learning objectives**:
- Generate Ising model data for phase classification
- Engineer features from physical observables
- Train classical ML models on quantum data

**Session structure**:
- **Minutes 0-15**: Week 1 recap, Assignment 1 return (L1)
  - Discuss common mistakes
  - Highlight excellent solutions (anonymized)
- **Minutes 15-45**: Quantum phase transitions & order parameters (R1)
  - Classical vs quantum phase transitions
  - Magnetization, correlation functions
- **Minutes 45-60**: **BREAK**
- **Minutes 60-90**: Hands-on Lab 10-11 - Data generation & features (L2)
  ```python
  # Monte Carlo simulation of Ising model
  # Calculate observables
  # Feature engineering
  ```
- **Minutes 90-120**: Hands-on Lab 12 - Model training (R2)
  - Random Forest implementation
  - Cross-validation strategies

**After-Session support**: Evening tutorial on scikit-learn basics

#### Session 7: Wednesday, March 4 (2 hours) - Unsupervised learning for physics discovery

**Learning objectives**:
- Apply PCA and t-SNE to quantum state visualization
- Cluster quantum states to discover hidden phases
- Use autoencoders for quantum tomography

**Session structure**:
- **Minutes 0-15**: When labels are unavailable in physics (L1)
- **Minutes 15-45**: Clustering algorithms for physics data (R1)
  - K-means, DBSCAN
  - Physical interpretation of clusters
- **Minutes 45-60**: **BREAK**
- **Minutes 60-90**: Hands-on Lab 13-14 - Visualization & clustering (L2)
  ```python
  # PCA on entanglement patterns
  # K-means on measurement data
  ```
- **Minutes 90-120**: Hands-on Lab 15 - Autoencoders (R2)
  - Compressed sensing for tomography
  - *Pair work*: Students collaborate on clustering interpretation

**After-Session support**: Evening tutorial on dimensionality reduction

#### Session 8: Thursday, March 5 (2 hours) - Physics-Informed Neural Networks (PINNs)

**Learning objectives**:
- Understand Physics-Informed Neural Networks
- Embed physical laws as constraints in loss functions
- Solve Schrödinger equation with neural networks

**Session structure**:
- **Minutes 0-15**: What makes a NN "physics-informed"? (L1)
  - PDE loss: `loss = MSE(data) + λ * MSE(PDE_residual)`
- **Minutes 15-45**: PINN for Schrödinger equation (R1)
  - Ground state search
  - Eigenvalue problems
- **Minutes 45-60**: **BREAK**
- **Minutes 60-90**: Hands-on Lab 16 - PINN implementation (L2)
  ```python
  # Define PDE residual
  # Train network for 1D potential
  # Compare with analytical solution
  ```
- **Minutes 90-120**: Advanced PINN applications (R2)
  - Quantum control optimization
  - Hamiltonian learning
  - *Active learning*: Students propose custom potentials

**After-Session support**: Evening tutorial on automatic differentiation

#### Session 9: Friday, March 6 (2 hours) - Neural Network Quantum States

**Learning objectives**:
- Represent quantum states as state functions with neural networks
- Implement Restricted Boltzmann Machines for quantum states
- Perform variational Monte Carlo calculations

**Session structure**:
- **Minutes 0-15**: Neural network representation of state functions (L1)
  - RBM architecture
  - Capacity and entanglement
- **Minutes 15-45**: Variational Monte Carlo method (R1)
  - Stochastic reconfiguration
  - Energy minimization
- **Minutes 45-60**: **BREAK**
- **Minutes 60-90**: Hands-on Lab 19-20 - RBM implementation (L2)
  ```python
  # Define RBM for quantum state
  # Train on small spin system
  # Sample from wavefunction
  ```
- **Minutes 90-120**: Quantum state tomography with NNs (R2)
  - Reconstruct state from measurements
  - Compare fidelity

**Assignment 2 handout**: Thursday 18:00 (covers Sessions 6-10)
- Individual work, LaTeX-typed
- Due: Sunday 23:59
- Topics: Phase classification, PINN, or RBM implementation

**After-Session support**: Evening tutorial for assignment clarification  
**Additional resources**: 
- Qiskit Nature Tutorials: https://qiskit-community.github.io/qiskit-nature/tutorials/index.html
- PennyLane Quantum Chemistry: https://pennylane.ai/qml/demos/quantum-chemistry/

#### Session 10: Saturday, March 7 (2 hours) - Quantum Machine Learning for Molecules

**Learning objectives**:
- Prepare molecular data for quantum algorithms
- Implement variational quantum classifiers
- Use quantum kernels for molecular similarity

**Session structure**:
- **Minutes 0-15**: Assignment 2 Q&A (L1)
- **Minutes 15-45**: **QUIZ 2** (45 minutes) - Sessions 6-10 material (R1)
  - Short answer on ML concepts
  - Conceptual questions on PINNs and RBMs
- **Minutes 45-60**: **BREAK**
- **Minutes 60-90**: Hands-on Lab 22-23 - Molecular data & classifiers (L2)
  ```python
  # Load molecules from XYZ
  # Encode features into quantum circuits
  # Train VQC for property prediction
  ```
- **Minutes 90-120**: Quantum kernel methods (R2)
  - SVM with quantum kernel
  - Performance comparison

**Quiz 2 details**:
- Duration: 45 minutes
- Focus: Understanding of ML applications in physics
- Individual assessment

**Weekend**: Students work on Assignment 2 (6-8 hours expected)

---


---

### Phase 3: Advanced Topics & Final Projects (Week 3: March 10-14, 2026)
*"Integration and execution"*

**Week 3 pedagogical notes**:
- **Group work**: Students collaborate in groups of 2-3 for final project
- **Board strategy**: L1-R1 for project guidance, L2-R2 for group work support
- **Active learning**: Students present work-in-progress on Wednesday/Thursday
- **Tutor role**: Intensive support during project implementation
- **Oral defense**: Friday presentations with random presenter selection
- **No quiz 3**: Replaced by group project assessment

#### Session 11: Tuesday, March 10 (2 hours) - Materials discovery pipeline

**Learning objectives**:
- Design Active Learning loops for materials discovery
- Implement Bayesian optimization with quantum models
- Build generative models for molecular design

**Session structure**:
- **Minutes 0-15**: Week 2 recap, Assignment 2 return (L1)
- **Minutes 15-45**: **QUIZ 3** (45 minutes) - Covers Weeks 1-2 material (R1)
  - Comprehensive assessment of quantum ML concepts
  - Individual work
- **Minutes 45-60**: **BREAK**
- **Minutes 60-90**: Hands-on Lab 25-26 - Active learning & VAE (L2)
  ```python
  # Implement search loop
  # VAE for molecule generation
  ```
- **Minutes 90-120**: Case study: Catalyst discovery (R2)
  - Define target properties
  - Analyze discovered candidates

**After-Session support**: Evening tutorial on project brainstorming

#### Session 12: Wednesday, March 11 (2 hours) - Project setup & data curation

**Learning objectives**:
- Define project scope and feasibility
- Curate and preprocess datasets
- Establish classical baselines

**Session structure**:
- **Minutes 0-15**: Project ideation guidance (L1)
  - Three project options provided
  - Students can propose custom projects
- **Minutes 15-45**: Group formation & project selection (R1)
  - Groups of 2-3 students
  - Balance skills within groups
- **Minutes 45-60**: **BREAK**
- **Minutes 60-90**: Hands-on workshop - Data preparation (L2)
  ```python
  # Load and clean datasets
  # Classical baseline implementation
  # Resource estimation
  ```
- **Minutes 90-120**: Architecture design review (R2)
  - Each group presents initial design (2 minutes)
  - Feedback from lecturer and peers

**Assignment 3 handout**: Tuesday (latest, covers group project)
- Group work, LaTeX-typed report + oral defense
- Report due: Friday 23:59
- Oral defense: Friday Session 15

**After-Session support**: Evening tutorial for project-specific questions

#### Session 13: Thursday, March 12 (2 hours) - Model implementation & training

**Learning objectives**:
- Implement quantum ML models
- Apply training strategies for quantum circuits
- Monitor training and detect issues

**Session structure**:
- **Minutes 0-15**: Training strategies for quantum models (L1)
  - Layer-wise training
  - Learning rate schedules
  - Gradient issues
- **Minutes 15-45**: Progress check - Groups present status (R1)
  - Each group: 3-minute update
  - Challenges and blockers
- **Minutes 45-60**: **BREAK**
- **Minutes 60-120**: Hands-on workshop - Implementation (L2-R2)
  - Group work with tutor support
  - Code reviews on demand
  - Debugging assistance
  - *Active Learning*: Peer debugging sessions

**After-Session support**: Evening tutorial for debugging complex issues

#### Session 14: Friday, March 13 (2 hours) - Evaluation & reproducibility

**Learning objectives**:
- Evaluate model performance rigorously
- Conduct ablation studies
- Create reproducible research artifacts

**Session structure**:
- **Minutes 0-15**: Evaluation metrics for QML (L1)
  - Statistical significance testing
  - Resource-performance trade-offs
- **Minutes 15-45**: Ablation study design (R1)
  - Remove quantum components
  - Vary circuit depth/width
- **Minutes 45-60**: **BREAK**
- **Minutes 60-90**: Hands-on workshop - Evaluation (L2)
  ```python
  # Test set evaluation
  # Ablation experiments
  # Statistical tests
  ```
- **Minutes 90-120**: Reproducibility checklist (R2)
  - Requirements.txt/environment.yml
  - Documentation standards
  - Final report structure

**After-Session support**: Evening tutorial for LaTeX formatting

#### Session 15: Saturday, March 14 (2 hours) - Group oral presentations

**Learning objectives**:
- Present work orally with slides
- Defend technical decisions
- Evaluate peer work constructively

**Session structure**:
- **Minutes 0-10**: Presentation guidelines (L1)
  - 5-7 minutes per group
  - Random presenter selection
  - Q&A format
- **Minutes 10-90**: **GROUP PRESENTATIONS** (L1-R1-L2-R2)
  - Group 1: 7 min presentation + 3 min Q&A
  - Group 2: 7 min presentation + 3 min Q&A
  - Group 3: 7 min presentation + 3 min Q&A
  - *Random presenter selected at start of each presentation*
- **Minutes 90-105**: **BREAK**
- **Minutes 105-120**: Peer evaluation & closing (R2)
  - Students submit peer evaluations
  - Course wrap-up and feedback
  - Discussion of future directions

**Presentation requirements**:
- Problem statement (1 slide)
- Methodology with code snippets (2-3 slides)
- Results and comparison to baselines (2 slides)
- Challenges and lessons learned (1 slide)

**Peer evaluation form**:
- Technical implementation (30%)
- Innovation/creativity (20%)
- Results quality (30%)
- Presentation clarity (20%)

**Final submission**: All reports due by Friday 23:59

---

## Assessment details

### Assessment framework (AIMS Standard)

#### Assessment components

##### 1. Weekly assignments (60% of final grade)

**Week 1 & 2: Individual assignments**
- **Format**: LaTeX-typed, individual work
- **Handout**: Thursday by 18:00 (covering material through Friday)
- **Deadline**: Sunday 23:59
- **Expected effort**: 6-8 hours per assignment
- **Marking**: Completed within 48 working hours (excluding weekends)
- **Return**: Corrected copies with comments (marks/grades recorded separately)
- **Weight**: 20% each (Week 1: 20%, Week 2: 20%)

**Week 3: Group assignment**
- **Format**: LaTeX-typed report + oral defense with slides
- **Group size**: 2-3 students (randomly assigned or student-chosen)
- **Handout**: Tuesday of Week 3 (latest)
- **Report deadline**: Friday 23:59
- **Oral defense**: Last day of Week 3
- **Presentation**: Each group member must be prepared to present (presenter chosen randomly)
- **Weight**: 20%

##### 2. Weekly quizzes (30% of final grade)
- **Frequency**: One quiz per week (3 total)
- **Duration**: Maximum 1 hour
- **Timing**: Can be in-class or separate from lecture time
- **Content**: Assesses understanding of material from previous lectures
- **Purpose**: Quick feedback, identify students needing support, encourage continuous study
- **Weight**: 10% each (Week 1 quiz: 10%, Week 2 quiz: 10%, Week 3 quiz: 10%)

##### 3. Participation & engagement (10% of final grade)
- In-class questions and discussions
- Tutorial attendance and participation
- Peer evaluation (Week 3 group work)

### Grading scheme (AIMS Standard)

| Marks | Grade | Description |
|-------|-------|-------------|
| 85-100 | Distinction | Exceptional mastery of course content |
| 80-84.9 | Very Good Pass | Excellent understanding with minor gaps |
| 70-79.9 | Good Pass | Solid understanding of core concepts |
| 60-69.9 | Pass | Satisfactory understanding |
| 0-59.9 | Fail | Insufficient understanding |

**Distinction award process**: Short jury meeting (lecturer + tutors) required before awarding Distinction to ensure mastery of content.

### Re-sit policy
- Students who fail (<60) may re-sit with one comprehensive assignment
- Maximum grade after re-sit: Pass
- Students with justified absence (illness) can re-take and potentially earn Distinction

### Academic integrity
- Collaboration encouraged on ideas and strategies
- **Strictly forbidden**: Sharing detailed solutions or LaTeX code
- Students must be able to explain their solutions orally
- All work must be in student's own words and well understood

### Week 1 Assessment cycle (Feb 23-28)

**Saturday, Feb 28 morning (before Session 1)**:
- Lecturer meets with tutors and academic director
- Review course plan, coordinate with other courses
- Discuss assignment difficulty and coverage

**Saturday, Feb 28 at 18:00 - Assignment 1 handout**:
- Distributed to all students via email/learning platform
- Covers Sessions 1-5 material
- Individual work, LaTeX-typed
- **Framework focus**: 60% PennyLane, 40% Qiskit
- Topics: PennyLane quantum nodes, hybrid models, Qiskit hardware basics, framework comparison

**Saturday, Feb 28 - Quiz 1**:
- Administered during Session 5 (45 minutes)
- Individual assessment, no collaboration
- Focus: Understanding of quantum frameworks

**Sunday, Mar 2 at 23:59 - Assignment 1 due**:
- Electronic submission
- Must be student's own work, well understood

**Wednesday, Mar 5 - Wednesday, Mar 5 - Marking**:
- Tutors mark horizontally (one question for all students)
- Lecturer cross-checks comments and marks
- Marks recorded separately from returned copies
- Only comments appear on returned assignments

**Wednesday, Mar 5 - Return assignment 1**:
- Corrected copies returned to students
- Solutions presented orally (no printed solutions)
- Students can ask for elaboration on comments

### Week 2 Assessment cycle (Mar 2-7)

**Saturday, Mar 7 at 18:00 - Assignment 2 handout**:
- Covers Sessions 6-10 material
- Individual work, LaTeX-typed
- **Framework focus**: 70% PennyLane, 30% Qiskit
- Topics: Neural network quantum states (PennyLane), quantum kernels (Qiskit), molecular classification

**Saturday, Mar 7 - Quiz 2**:
- Administered during Session 10 (45 minutes)
- Focus: ML applications in physics and QML algorithms

**Sunday, Mar 9 at 23:59 - Assignment 2 due**:
- Electronic submission

**Wednesday, Mar 12 - Wednesday, Mar 12 - Marking & return**:
- Same process as Week 1
- Solutions presented orally

### Week 3 Assessment cycle (Mar 9-14)

**Wednesday, Mar 11 - Assignment 3 handout**:
- Group project assignment
- Groups of 2-3 students
- **Framework choice**: Students select PennyLane or Qiskit based on project needs
- Covers end-to-end QML pipeline

**Saturday, Mar 14 at 23:59 - Assignment 3 report due**:
- LaTeX-typed group report
- All group members must understand all content

**Saturday, Mar 14 Session 15 - Oral defense**:
- Group presentations (5-7 minutes each)
- Random presenter selection
- Q&A directed to specific student first, then group
- Jury: Lecturer + tutors (if needed for grade decisions)

### Grade calculation

**Component weights** (Lecturer/Tutors discretion, example scheme):
- Assignment 1: 20%
- Assignment 2: 20%
- Assignment 3 (group): 20%
- Quiz 1: 10%
- Quiz 2: 10%
- Quiz 3: 10%
- Participation: 10%

**Distinction award process**:
- Short jury meeting (lecturer + tutors) before awarding distinction (≥85)
- Ensures mastery of course content
- Discusses borderline cases (students on limit between grades)

**Re-sit policy**:
- Students who fail (<60) may re-sit with one comprehensive assignment
- Maximum grade after re-sit: Pass
- Students with justified absence can re-take and earn distinction

---

## Resource requirements

### Software installation (Before Week 1)

**PennyLane-first installation** (primary framework)
```bash
# PennyLane Framework (Primary for QML)
pip install pennylane==0.36
pip install pennylane-qiskit      # For Qiskit backend integration
pip install pennylane-lightning   # High-performance C++ simulator

# Qiskit Framework (Secondary, for quantum chemistry & hardware)
pip install qiskit==2.3
pip install qiskit-aer            # Simulators
pip install qiskit-machine-learning # QML algorithms
pip install qiskit-algorithms     # VQE, QAOA, etc.
pip install qiskit-nature         # Quantum chemistry (essential for Week 2)

# Classical ML & Scientific Computing
pip install numpy scipy scikit-learn pandas matplotlib seaborn
pip install torch                 # For hybrid models (PyTorch)

# Quantum Chemistry (Required for materials module)
pip install pyscf                 # Classical quantum chemistry
pip install rdkit                 # Molecular manipulation

# Development Tools
pip install jupyter notebook jupyterlab
pip install tqdm tensorboard      # Training visualization
```

**Support**: Evening tutorials in Week 1 (Sessions 1-2) will focus on installation troubleshooting. Students must complete installation before Session 3.

### Computational resources
- **Minimum**: Laptop with 8GB RAM for simulators (up to 12-15 qubits)
- **Recommended**: Access to HPC cluster for larger simulations (20+ qubits)
- **Optional**: IBM Quantum Experience account for real hardware access
- **Internet**: Download videos beforehand (connection sometimes unstable)

### Datasets provided
- Ising model configurations (pre-generated, various temperatures)
- Small molecule library (20-30 molecules, XYZ format)
- Quantum measurement datasets (simulated)
- Synthetic quantum state tomography data
- Pre-trained models for transfer learning

### Library resources
- **Note**: AIMS library not fully equipped
- **Solution**: Lecturer should share digital materials, papers, books
- **References**: Provide download links or digital copies

---

## Tutor support & responsibilities

### Tutor duties
1. **Academic support**
   - Attend all lectures, take notes, maintain log book
   - Provide 2 hours/week of evening tutorials (Tue/Thu or Tue/Wed)
   - Help students with assignment questions and debugging
   - Explain lecture content during tutorials

2. **Assignment support**
   - Assist with assignment construction (discuss with lecturer)
   - Mark assignments horizontally (one exercise for all students)
   - Follow lecturer's marking scheme and solutions
   - Provide detailed comments on student work

3. **Classroom support**
   - Roam classroom during practical sessions
   - Provide immediate help with coding/debugging
   - Ask clarifying questions during lectures (when appropriate)
   - Monitor student engagement and identify struggling students

4. **Coordination**
   - Attend Monday morning coordination meetings
   - Sign lecturer's log book at end of course
   - Support academic director with public engagement as needed

### Tutor-led evening tutorials (2 hours/week)

**Week 1 tutorial**
- Tuesday: Qiskit installation troubleshooting
- Thursday: PennyLane gradients and optimization

**Week 2 tutorial**
- Tuesday: scikit-learn refresher for physics data
- Thursday: PINN debugging strategies

**Week 3 tutorial**
- Tuesday: Project-specific debugging
- Wednesday: LaTeX formatting and report writing

**Tutorial format**
- First hour: Review of difficult concepts from lectures
- Second hour: Problem-solving and assignment help
- Interactive, student-driven questions

### Weekly coordination & support

#### Weekly meetings (Monday mornings)
- **Attendees**: Lecturer, tutors, academic director
- **Purpose**: Coordinate assignments, discuss ongoing courses, address issues
- **Duration**: 30-45 minutes

### Lecturer office hours
- **Location**: On-campus office provided
- **Schedule**: Fixed time slots communicated to students
- **Purpose**: One-on-one discussions, assignment clarification, deeper exploration
- **Availability**: 24/7 learning environment - students can approach outside formal hours

### Wednesday seminars
- **Timing**: Wednesday afternoons
- **Opportunity**: Lecturer encouraged to present once during their stay
- **Audience**: Tutors, students, researchers, PhD students
- **Format**: Research or topic presentation

### After the course
1. **Marking completion**
   - Ensure all assignments marked and returned
   - Submit final grades to academic director
   - Provide feedback for course improvement

2. **Essay phase supervision** (optional but appreciated)
   - Supervise 1-3 students for their thesis work
   - Provide topic guidance and mentorship

---

## Course evaluation & feedback

### Mid-course check (End of week 2)
- Anonymous feedback form
- What's working well?
- What needs improvement?
- Pace: Too fast / Too slow / Just right?
- Difficulty: Too hard / Too easy / Just right?

### End-of-course evaluation
- Comprehensive feedback survey
- Assessment of learning outcomes
- Suggestions for future iterations
- Tutor performance feedback

### Continuous improvement
- Adjust tutorials based on quiz performance
- Modify assignment difficulty based on completion rates
- Update examples based on student interests
- Refine time allocations based on session flow

---

## Extended learning resources

### PennyLane resources (Primary framework)
- **PennyLane Codebook** (Essential pre-course): https://pennylane.ai/codebook
  - Module 1: Quantum circuits & QNodes
  - Module 2: Gradients & Optimization
  - Module 3: Hybrid models
- [PennyLane QML Demos](https://pennylane.ai/qml/demos/) - 100+ practical examples
- [PennyLane Documentation](https://docs.pennylane.ai/)
- [PennyLane-Qiskit Plugin](https://docs.pennylane.ai/projects/qiskit/)

### Qiskit resources (Secondary framework)
- [Qiskit Machine Learning](https://qiskit-community.github.io/qiskit-machine-learning/) - QML algorithms
- [Qiskit Nature](https://qiskit-community.github.io/qiskit-nature/) - Quantum chemistry
- [Qiskit Algorithms](https://qiskit-community.github.io/qiskit-algorithms/) - VQE, QAOA, etc.
- [Qiskit Tutorials](https://qiskit.org/documentation/tutorials.html)
- [IBM Quantum Learning](https://learning.quantum.ibm.com/)

### General resources
- [QOSF Tutorials](https://github.com/qosf/tutorials) - Quantum open source foundation
- [Quantum Machine Learning in the NISQ era](https://arxiv.org/abs/2012.11922) (arXiv)
- [Supervised learning with quantum computers](https://arxiv.org/abs/2106.08811) (arXiv)

### Research papers for further reading
- **Foundational**:
  - "Quantum Machine Learning in the NISQ era" (arXiv:2012.11922)
  - "Supervised learning with quantum computers" (arXiv:2106.08811)
  - "Variational quantum algorithms" (arXiv:2012.09265)
- **Advanced**:
  - "Modern applications of machine learning in quantum sciences" (arXiv:2204.04198)
  - "Quantum machine learning with quantum kernels" (arXiv:2011.01938)

### Community resources
- **Qiskit slack**: slack.qiskit.org
- **PennyLane forum**: https://discuss.pennylane.ai/
- **Quantum Open Source Foundation**: https://qosf.org/
- **IBM Quantum community**: https://quantum.ibm.com/

### Books & Textbooks
- Primary: *Machine Learning in Quantum Sciences* (Cambridge, 2025)
- Supplementary:
  - *Quantum Computation and Quantum Information* (Nielsen & Chuang)
  - *Hands-On Machine Learning* (Géron)
  - *Deep Learning* (Goodfellow et al.)

---

## Emergency procedures & contingencies

### Technical issues
- **Internet failure**: Download all videos, datasets, and materials beforehand
- **Power outage**: Have printed handouts of key code and concepts
- **Software installation failures**: Prepare USB drives with offline installers
- **Simulator crashes**: Have pre-generated results for demonstration

### Student issues
- **Struggling students**: Identify via quizzes, provide extra tutoring
- **Advanced students**: Offer bonus challenges, research-level extensions
- **Absent students**: Require makeup work, coordinate with academic director
- **Group conflicts**: Mediate, adjust groups if necessary, document issues

### Lecturer issues
- **Illness**: Coordinate with academic director for substitute
- **Travel delays**: Have first 2 sessions pre-recorded as backup
- **Material overruns**: Prioritize core concepts, move extras to tutorials

---

## Appendices

### Appendix A: Lab index & Time tracking

| Lab # | Topic | Framework | Difficulty | Duration | Session |
|-------|-------|-----------|------------|----------|---------|
| 1-3 | Qiskit setup & basics | Qiskit | Beginner | 1.5 hrs | 1, 2 |
| 4-6 | PennyLane basics | PennyLane | Beginner | 1.5 hrs | 3, 4 |
| 7-9 | Framework comparison | Both | Intermediate | 1.5 hrs | 5 |
| 10-12 | Phase classification | Classical ML | Intermediate | 1.75 hrs | 6 |
| 13-15 | Unsupervised learning | Classical ML | Intermediate | 1.5 hrs | 7 |
| 16-18 | PINNs | PyTorch/TF | Advanced | 2.5 hrs | 8 |
| 19-21 | Neural network quantum states | PennyLane | Advanced | 2 hrs | 9 |
| 22-24 | Molecular QML | Qiskit/PennyLane | Advanced | 2 hrs | 10 |
| 25-27 | Materials discovery | Hybrid | Advanced | 1.5 hrs | 11 |
| 28-36 | Final project | Student choice | Advanced | 6 hrs | 12, 13, 14 |

**Total labs**: 36  
**Total practical hours**: 20 (in-session) + 6 (tutorials) = 26 hours  
**Theory hours**: 10 (in-session)  
**Student work hours**: 18 (assignments)  
**Grand total**: 54 hours (30 contact + 24 independent)

### Appendix B: Detailed Lab modules

#### Module 1.1: Qiskit basics - 2 Hours (Session 1)
**Framework focus**: Qiskit (100%)
**Learning path**: Foundation for hardware access and quantum chemistry

**Theory (30 min)**: 
- Quantum circuit model recap and Qiskit architecture
- IBM Quantum platform overview and account setup
- Qiskit components: Terra, Aer, and Visualization

**Practical (90 min)** - Hands-on Labs 1-2:
- **Lab 1**: Environment setup and verification
  ```bash
  pip install qiskit qiskit-aer qiskit-visualization
  python -c "import qiskit; print(f'Qiskit version: {qiskit.__version__}')"
  ```
- **Lab 2**: First quantum circuits with visualization
  - Create quantum registers (2-3 qubits)
  - Apply X, H, CNOT gates
  - Measure and visualize results with `plot_histogram()`
  - *Deliverable*: 3 functional quantum circuits with measurement statistics

**Connection to framework strategy**: Qiskit provides essential hardware access and is the industry standard for quantum chemistry (Session 10). Students learn Qiskit first to appreciate PennyLane's QML-focused design later.

**After-session support**: Evening tutorial for installation troubleshooting
**Additional resources**: Qiskit Machine Learning tutorials, PennyLane Codebook Module 1 (preview)

#### Module 1.2: PennyLane Basics & Quantum Nodes - 2 Hours (Session 3)
**Framework focus**: PennyLane (100%)
**Learning path**: Primary QML framework - differentiable programming

**Theory (30 min)**:
- PennyLane's differentiable programming paradigm (contrast with Qiskit)
- QNodes as trainable functions and automatic gradient computation
- Device-agnostic programming and backend integration (including Qiskit)

**Practical (90 min)** - Hands-on Labs 4-5:
- **Lab 4**: PennyLane installation and first quantum node
  ```bash
  pip install pennylane pennylane-qiskit pennylane-lightning
  ```
- **Lab 5**: Parameterized circuits and optimization
  - RX, RY, RZ gates with trainable parameters
  - Gradient computation with autograd
  - Built-in optimizers (Adam, Adagrad)
  - *Deliverable*: Optimized 2-qubit circuit with <0.1% error

**Connection to framework strategy**: PennyLane is the primary framework for QML. Its native ML integration makes it superior for hybrid models (Session 4) and variational algorithms (Sessions 9, 11).

**After-session support**: Evening tutorial for gradient debugging
**Additional resources**: PennyLane Codebook Module 2, Qiskit-PennyLane plugin docs

#### Module 1.3: Framework Comparison & VQE - 2 Hours (Session 5)
**Framework focus**: Both (50% PennyLane, 50% Qiskit)
**Learning path**: Compare frameworks to inform project decisions

**Theory (30 min)**:
- When to use PennyLane vs Qiskit: Decision tree and use cases
- Circuit optimization techniques (transpilation, manual reduction)
- Resource estimation: qubits, depth, gate counts

**Practical (90 min)** - Hands-on Labs 7-9:
- **Lab 7**: Side-by-side VQE implementation
  ```python
  # Same 2-qubit VQE problem in both frameworks
  # Compare: code complexity, performance, flexibility
  ```
- **Lab 8**: Circuit optimization comparison
  - Qiskit transpilation vs PennyLane optimization
  - Manual optimization strategies
- **Lab 9**: Reproducibility and version control for quantum experiments
  - *Deliverable*: Performance comparison report with metrics

**Connection to framework strategy**: Students must understand both frameworks' strengths. PennyLane excels at QML and hybrid models; Qiskit dominates quantum chemistry and hardware access.

#### Module 2.1: Phase classification & Ising model - 2 Hours (Session 6)
**Framework focus**: Classical ML (scikit-learn, PyTorch)
**Learning path**: Apply classical ML to quantum physics data

**Theory (45 min)**:
- Quantum vs classical phase transitions and order parameters
- Supervised learning workflow for physics data
- Feature engineering from physical observables

**Practical (75 min)** - Hands-on Labs 10-12:
- **Lab 10**: Ising model Monte Carlo simulation
  ```python
  # Generate spin configurations at different temperatures
  # Calculate magnetization, energy, correlation functions
  ```
- **Lab 11**: Feature engineering (convolutional features, two-point correlations)
- **Lab 12**: Training classifiers (Random Forest, Neural Networks)
  - *Deliverable*: Phase classifier with 95% accuracy on test set

**Connection to framework strategy**: Classical ML provides foundation before introducing quantum approaches. Students learn to work with physics data and evaluate model performance.

**After-session support**: Evening tutorial on scikit-learn basics

**Project**: Build a classifier that identifies paramagnetic/ferromagnetic phases with 95% accuracy

#### Module 2.2: Unsupervised Learning for Physics discovery - 2 Hours (Session 7)
**Framework focus**: Classical ML (scikit-learn, PyTorch)
**Learning path**: Discover hidden patterns without labels

**Theory (30 min)**:
- When labels are unavailable in physics
- Clustering algorithms (K-means, DBSCAN) and physical interpretation
- Dimensionality reduction (PCA, t-SNE) for quantum states

**Practical (90 min)** - Hands-on labs 13-15:
- **Lab 13**: PCA/t-SNE for entanglement pattern visualization
- **Lab 14**: Clustering quantum measurement data (K-means, DBSCAN)
- **Lab 15**: Autoencoders for compressed sensing in quantum tomography
  - *Deliverable*: Discover unknown phase transitions in synthetic data

**Connection to framework strategy**: Unsupervised learning complements supervised approaches. Students learn to find patterns when ground truth is unavailable.

**After-session support**: Evening tutorial on dimensionality reduction

**Project**: Discover unknown phase transitions in synthetic quantum data using clustering

#### Module 2.3: Physics-Informed Neural Networks (PINNs) - 2 Hours (Session 8)
**Framework focus**: Classical ML (PyTorch/TensorFlow)
**Learning path**: Embed physics laws into neural network loss functions

**Theory (30 min)**:
- What makes a neural network "physics-informed"
- PDE loss: `loss = MSE(data) + λ * MSE(PDE_residual)`
- Applications: Schrödinger equation, quantum control, Hamiltonian learning

**Practical (90 min)** - Hands-on Labs 16-17:
- **Lab 16**: PINN for 1D Schrödinger equation ground state
- **Lab 17**: Quantum control optimization and Hamiltonian learning
  - *Deliverable*: Solve custom potential and compare with analytical solution

**Connection to framework strategy**: PINNs bridge classical DL and quantum physics. Students learn to incorporate domain knowledge into ML models.

**After-session support**: Evening tutorial on automatic differentiation

#### Module 2.4: Neural Network Quantum states - 2 Hours (Session 9)
**Framework focus**: PennyLane (Primary)
**Learning path**: Represent wavefunctions with neural networks

**Theory (45 min)**:
- Neural network representation of quantum states (RBMs, deep networks)
- Variational Monte Carlo method and stochastic reconfiguration
- Capacity, entanglement, and symmetry implementation

**Practical (75 min)** - Hands-on Labs 19-21:
- **Lab 19**: RBM for quantum state representation (4-6 qubits)
- **Lab 20**: Variational Monte Carlo ground state search
- **Lab 21**: Neural network quantum state tomography
  - *Deliverable*: Find ground state of 4-qubit transverse Ising model

**Connection to framework strategy**: PennyLane's automatic differentiation is ideal for neural quantum states. This is core QML content that showcases PennyLane's strengths.

**After-session support**: Evening tutorial for VMC debugging

#### Module 2.5: Molecular QML & Quantum kernels - 2 Hours (Session 10)
**Framework focus**: Qiskit (Primary for chemistry)
**Learning path**: Quantum chemistry and kernel methods

**Theory (45 min)**:
- Molecular representation for quantum algorithms
- Qiskit Nature for quantum chemistry simulations
- Quantum kernel methods and QSVM

**Practical (75 min)** - Hands-on Labs 22-24:
- **Lab 22**: Molecular data preparation with RDKit and PySCF
- **Lab 23**: Variational Quantum Classifier for molecular properties
- **Lab 24**: Quantum kernel SVM implementation
  - *Deliverable*: Predict molecular property (e.g., HOMO-LUMO gap) with VQC

**Connection to framework strategy**: Qiskit Nature is the gold standard for quantum chemistry. Students learn when Qiskit's specialized tools are essential.

**Additional resources**: Qiskit Nature tutorials, PennyLane quantum chemistry demos

#### Module 3.1: Materials discovery pipeline - 2 Hours (Session 11)
**Framework focus**: PennyLane (Recommended)
**Learning path**: Active learning for materials science

**Theory (30 min)**:
- Active learning loops: classical surrogate + quantum validation
- Bayesian optimization with quantum models
- Acquisition functions and exploration/exploitation trade-off

**Practical (90 min)** - Hands-on Labs 25-27:
- **Lab 25**: Building quantum-enhanced materials search loop
- **Lab 26**: VAE for molecular design generation
- **Lab 27**: Case study: Searching for better catalysts
  - *Deliverable*: Design 3-iteration active learning loop

**Connection to framework strategy**: Demonstrates end-to-end pipeline with PennyLane. Students see how QML integrates with classical methods for real applications.

#### Module 3.2: Project setup & data curation - 2 Hours (Session 12)
**Framework focus**: Student Choice (PennyLane or Qiskit)
**Learning path**: Define and scope final project

**Theory (30 min)**:
- QML development lifecycle and project scoping
- Data quality requirements for quantum algorithms
- Resource estimation and feasibility assessment

**Practical (90 min)** - Workshop Labs 28-30:
- **Lab 28**: Project ideation and selection (3 options provided)
- **Lab 29**: Data collection, cleaning, and classical baseline
- **Lab 30**: Framework selection and architecture design
  - *Deliverable*: Project proposal with data pipeline and architecture

**Connection to framework strategy**: **Student choice** of framework based on project needs. Chemistry projects → Qiskit; ML/optimization → PennyLane.

**Assignment 3 handout**: Tuesday (covers group project)

#### Module 3.3: Model implementation & training - 3 Hours (Session 13)
**Framework focus**: Student Choice (continued)
**Learning path**: Build and train quantum ML models

**Theory (30 min)**:
- Debugging QML models and training instabilities
- Hyperparameter tuning for quantum circuits
- Gradient scaling and barren plateau mitigation

**Practical (150 min)** - Workshop Labs 31-33:
- **Lab 31**: Implement parameterized quantum circuit
- **Lab 32**: Apply training strategies (layer-wise, LR schedules)
- **Lab 33**: Monitor training and detect issues
  - *Deliverable*: Working trained model with diagnostics

**Connection to framework strategy**: Students apply their chosen framework to real problem. Tutors provide framework-specific support.

**After-session support**: Intensive evening tutorial for project debugging

#### Module 3.4: Evaluation & reproducibility - 2 Hours (Session 14)
**Framework focus**: Student Choice (continued)
**Learning path**: Evaluate models and create reproducible research

**Theory (30 min)**:
- Rigorous evaluation metrics for QML
- Ablation studies and statistical significance
- Reproducible research artifacts

**Practical (90 min)** - Workshop Labs 34-36:
- **Lab 34**: Test set evaluation and error analysis
- **Lab 35**: Ablation studies (remove quantum components, vary depth)
- **Lab 36**: Create reproducible package (requirements, docs, README)
  - *Deliverable*: Final report with evaluation metrics

**Connection to framework strategy**: Students compare against classical baselines and analyze resource-performance trade-offs.

**After-session support**: Evening tutorial on LaTeX formatting

#### Module 3.5: Group oral presentations - 1 Hour (Session 15)
**Framework focus**: Student Choice (presentation)
**Learning path**: Present and defend work

**Session structure**:
- **Minutes 0-10**: Presentation guidelines
- **Minutes 10-90**: Group presentations (5-7 min each + Q&A)
  - Each group member must be prepared (random presenter selection)
- **Minutes 90-105**: BREAK
- **Minutes 105-120**: Peer evaluation & course wrap-up

**Deliverables**:
- LaTeX-typed group report (submitted Friday 23:59)
- Oral defense with slides
- Peer evaluations

**Connection to framework strategy**: Students present framework choice rationale and demonstrate mastery of selected tools.

### Assessment strategy

#### Continuous assessment (60%)
- Lab completion (20%): All 36 labs must be submitted
- Mid-course checkpoint (20%): Working model after Phase 3
- Project proposal (20%): Quality of Phase 4.1 deliverable

#### Final project (40%)
- Implementation quality (15%)
- Results and analysis (15%)
- Presentation (10%)

#### Bonus points (up to 10%)
- Deploying on real quantum hardware
- Novel algorithmic contribution
- Exceptional visualization/documentation

---

### Course materials and resources

#### Available Documents
- **AIMS_Quantum_Summary.pdf** - Complete quantum curriculum outline
- **Draft curriculum Quantum Machine Learning.pdf** - ML in physical sciences course structure
- **Machine Learning in Quantum Sciences_Full2025.pdf** - Primary textbook

**Framework strategy**: This course adopts a **PennyLane-first approach** (60-70% of instruction) with strategic Qiskit integration (30-40%) for quantum chemistry and hardware access.

### Technical requirements

#### Software environment
- **Python**: 3.12.12 (available in environment)
- **Jupyter notebook/Lab**: For interactive tutorials
- **Quantum Chemistry libraries**: PySCF, RDKit
- **Quantum Computing frameworks**: 
  - **PennyLane** (Primary): 0.35.1 with Qiskit plugin
  - **Qiskit** (Secondary): **2.3+** with Nature, Algorithms, and Machine Learning
- **Machine Learning**: Standard ML libraries (NumPy, SciPy, scikit-learn, PyTorch)
- **Pre-course requirement**: Complete PennyLane Codebook Module 1

#### Computational resources
- Access to classical high-performance computing for quantum chemistry simulations
- Optional: Access to quantum computing simulators and/or cloud quantum hardware

### Course outline

#### Project work
Students will complete computational projects involving:
- Molecular structure modeling in first quantization
- Implementation of quantum algorithms
- Application of machine learning techniques to quantum problems

### Contact information

#### Course instructors
- **S. G. Nana Engo**: serge.nana-engo@facsciences-uy1.cm
  - Department of Physics, Faculty of Science, University of Yaounde I
- **Abraham PONRA**: abraham.ponra@aims-cameroon.org
  - Tutor | AIMS-Cameroon
- **Anicet Kammogne Djoum Nana**: anicet.kammogne@aims-cameroon.org
  - Tutor | AIMS-Cameroon

#### Programme administration
- **Institution**: African Institute for Mathematical Sciences (AIMS), Limbe, Cameroon
- **Academic year**: 2025-2026

### Document Control

**Course author**: S. G. Nana Engo  
**Academic Director**: Daniel Duviol Tcheutia  
**Institution**: AIMS Cameroon, Quantum Science Stream  
**Academic year**: 2025-2026  
**Course block**: [Block Number/Date]  

**Version history**:
- V1.0: January 31, 2026 - Initial AIMS-adapted version

**Approval**:
- [ ] Academic Director review
- [ ] Tutor team review
- [ ] Prerequisites verified
- [ ] Software installation tested

**Note for tutors**: This programme is designed to be comprehensive yet flexible. Adjust pacing based on student progress, spending more time on challenging concepts and moving quickly through familiar material. The goal is mastery, not coverage.
*"Learning to walk before running - Hands-on quantum circuit implementation"*