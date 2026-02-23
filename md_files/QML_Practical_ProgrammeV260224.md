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
**Location**: AIMS Cameroon Lecture Hall 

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
| Week 2 | 70% | 30% | PennyLane dominant for QML algorithms (Sessions 6-9), Qiskit used for molecular kernels (Session 9/10) |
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

**Pre-course action**: 
- Complete **Week 0: Foundation setup** (Lab 01 & Lab 02) focusing on Qiskit 1-Qubit and 2-Qubit Operations.
- Complete PennyLane Codebook Module 1 (2-3 hours) at https://pennylane.ai/codebook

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

### Active learning techniques
1. **Think-Pair-Share**: For conceptual questions
2. **Live coding**: Students suggest next steps during demonstrations
3. **Peer debugging**: Students help each other troubleshoot
4. **Gallery walk**: Project presentations with peer feedback
5. **Exit tickets**: End-of-session quick assessments

---

## Weekly breakdown

### 📅 Week 0: Foundation setup (February 23, 2026)
**Theme**: "Establishing the quantum baseline"
**Focus**: Self-paced introduction to fundamental quantum operations before the official start.
**Framework distribution**: 100% Qiskit

| Session | Date | Day | Time | Topic | Framework | Type | Deliverable |
|---------|------|-----|------|-------|-----------|------|-------------|
| 0 | Feb 23 | Mon | Self-paced | Qiskit 1-Qubit & 2-Qubit Operations | Qiskit | Lab | **Lab 01, 02** |

**Pedagogical rationale**: Establish a necessary baseline for quantum physics fundamentals (single-qubit operations, multi-qubit entanglement) and provide early awareness of hardware access, directly supporting the transition to differentiable quantum programming later in Week 1.

**Week 0 learning outcomes**:
- Initialize, manipulate, and measure single and multi-qubit systems in Qiskit (Lab 01, Lab 02).
- Visualize quantum data structures (statevectors, Bloch spheres).
- Comprehend the physical intuition behind quantum entanglement and multi-qubit operators.

---

### 📅 Week 1: Quantum framework foundation (February 24-28, 2026)
**Theme**: "Learning to walk before running - PennyLane-first approach"
**Focus**: Hands-on quantum circuit implementation with primary focus on PennyLane's differentiable programming
**Framework distribution**: 60% PennyLane, 40% Qiskit

| Session | Date | Day | Time | Topic | Framework | Type | Deliverable |
|---------|------|-----|------|-------|-----------|------|-------------|
| 1 | Feb 24 | Tue | 2 hrs | Qiskit basics - Installation & first circuits | Qiskit | Lecture/Lab | **Lab 11** |
| 2 | Feb 25 | Wed | 2 hrs | Qiskit circuits & Hardware | Qiskit | Lecture/Lab | **Lab 12** |
| 3 | Feb 26 | Thu | 2 hrs | PennyLane basics & Quantum nodes | **PennyLane** | Lecture/Lab | **Lab 13** |
| 4 | Feb 27 | Fri | 2 hrs | Hybrid models & Data encoding | **PennyLane** | Lecture/Lab | **Lab 14** |
| 5 | Feb 28 | Sat | 2 hrs | Framework comparison & VQE | Both | Lecture/Lab | **Lab 15** |

**Pedagogical rationale**: Start with Qiskit (Sessions 1-2) for basic quantum circuit concepts and hardware access, then transition to PennyLane (Sessions 3-4) as the primary QML framework. Session 5 explicitly compares both to help students understand when to use each.

**Tutorial support**: 2 hours (evening, Wed/Fri)  
**Assignment 1 handout**: Saturday, Feb 28 at 18:00  
**Assignment 1 due**: Sunday, Mar 2 at 23:59  
**Quiz 1**: Saturday, Feb 28 (last 30-45 min of session)  

**Week 1 learning outcomes**:
- Install and configure Qiskit and PennyLane
- Build and execute basic quantum circuits (Lab 11-12)
- Understand simulator vs. real hardware execution
- Create hybrid quantum-classical models (Lab 13-14)
- Implement Variational Quantum Eigensolver (Lab 15)

### 📅 Week 2: ML Applications in Physics & Materials (March 3-7, 2026)
**Theme**: "From theory to applications - PennyLane for QML"
**Focus**: Applying quantum machine learning to physical sciences with primary PennyLane implementation
**Framework distribution**: 70% PennyLane, 30% Qiskit

| Session | Date | Day | Time | Topic | Framework | Type | Deliverable |
|---------|------|-----|------|-------|-----------|------|-------------|
| 6 | Mar 3 | Tue | 2 hrs | Quantum Data Encoding | **PennyLane** | Lecture/Lab | **Lab 21** |
| 7 | Mar 4 | Wed | 2 hrs | Quantum Neural Networks (QNNs) | **PennyLane** + Torch | Lecture/Lab | **Lab 22** |
| 8 | Mar 5 | Thu | 2 hrs | Quantum Gradients & Training | **PennyLane** | Lecture/Lab | **Lab 23** |
| 9 | Mar 6 | Fri | 2 hrs | Quantum Kernels for Molecules | **Qiskit** vs PL | Lecture/Lab | **Lab 24** |
| 10 | Mar 7 | Sat | 2 hrs | Critical Reflection & Project Planning | Hybrid | Lecture/Lab | **Lab 25** |

**Pedagogical rationale**: Week 2 moves from data encoding (Session 6) to QNN architecture (Session 7) and advanced training/gradients (Session 8). Session 9 introduces Quantum Kernels using Qiskit/PennyLane for chemistry. Session 10 is a critical reflection and pivot to Week 3 projects.

**Tutorial support**: 2 hours (evening, Wed/Fri)  
**Assignment 2 handout**: Saturday, Mar 7 at 18:00  
**Assignment 2 due**: Sunday, Mar 9 at 23:59  
**Quiz 2**: Saturday, Mar 7 (last 30-45 min of session)  

**Week 2 learning outcomes**:
- Master data encoding strategies (Angle, Amplitude, Basis) - **Lab 21**
- Build and train Quantum Neural Networks (QNNs) - **Lab 22**
- Understand Quantum Natural Gradients (QNG) and Barren Plateaus - **Lab 23**
- Apply Quantum Kernels to molecular data - **Lab 24**
- Critically evaluate QML hype vs reality - **Lab 25**

### 📅 Week 3: Advanced topics & Final projects (March 10-14, 2026)
**Theme**: "Integration and execution - Student framework choice"
**Focus**: End-to-end QML pipelines with students choosing primary framework for projects
**Framework distribution**: 50% PennyLane, 50% Qiskit (student choice)

| Session | Date | Day | Time | Topic | Framework | Type | Deliverable |
|---------|------|-----|------|-------|-----------|------|-------------|
| 11 | Mar 10 | Tue | 2 hrs | Materials discovery pipeline | **PennyLane** | Lecture/Lab | **Lab 31** |
| 12 | Mar 11 | Wed | 2 hrs | Project setup & data encoding | Student choice | Workshop | **Lab 32** |
| 13 | Mar 12 | Thu | 2 hrs | Model implementation & training | Student choice | Workshop | **Lab 33** |
| 14 | Mar 13 | Fri | 2 hrs | Evaluation & reproducibility | Student choice | Workshop | **Lab 34** |
| 15 | Mar 14 | Sat | 2 hrs | **Group presentations** | Student choice | Oral defense | **Lab 35** |

**Pedagogical rationale**: Session 11 demonstrates materials discovery. Sessions 12-15 are dedicated to the Capstone Project, where students apply everything they've learned in a self-directed group project.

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

### Phase 0: Foundation setup (Week 0)
*(Labs 01-02: Self-paced)*

#### Session 0: Lab 01 & Lab 02 - Qiskit Foundations
- **Focus**: Essential 1-qubit quantum physics, Bloch sphere visualization, Pauli gates; Multi-qubit physics, tensor products, CNOT gates, Bell states.
- **Key concept**: Qubits, Entanglement, and fundamental quantum mechanics.

---

### Phase 1: Quantum framework foundation (Week 1: February 24-28, 2026)
*(Labs 11-15 optimized for Week 1)*

**Week 1 Pedagogical notes**:
- **Active learning focus**: Students code along in real-time
- **Deliverables**: Labs 11-15 (consolidated from previous 9-lab structure)

#### Session 1: Lab 11 - Qiskit Setup & First Circuits
- **Focus**: Installation, `QuantumCircuit`, `Aer` simulator.
- **Key concept**: The Quantum Circuit Model.

#### Session 2: Lab 12 - Simulators & Noise
- **Focus**: 'statevector' vs 'qasm_simulator', Noise models.
- **Key concept**: Real hardware constraints.

#### Session 3: Lab 13 - PennyLane Basics
- **Focus**: `qml.QNode`, autograd, parameterized gates (`RX`, `RY`).
- **Key concept**: Differentiable Quantum Programming.

#### Session 4: Lab 14 - Hybrid Models
- **Focus**: `qml.qnn`, PyTorch/TensorFlow integration.
- **Key concept**: The "sandwich" model (Classical-Quantum-Classical).

#### Session 5: Lab 15 - Framework Comparison (VQE)
- **Focus**: Solving H2 ground state in Qiskit vs PennyLane.
- **Key concept**: Variational Quantum Eigensolver (VQE).

---

### Phase 2: Machine Learning in fundamental Physics (Week 2: March 3-7, 2026)
*(Labs 21-25 optimized for QML depth)*

#### Session 6: Lab 21 - Quantum Data Encoding
**Tuesday, March 3**
- **Theory**: Feature Maps, Angle vs Amplitude vs Basis encoding.
- **Practice**: Implementing `AngleEmbedding` and `AmplitudeEmbedding`.
- **Takeaway**: How to load classical data into Hilbert space.

#### Session 7: Lab 22 - Quantum Neural Networks (QNNs)
**Wednesday, March 4**
- **Theory**: Variational Circuits, Ansatz capability, Hardware-Efficient Ansatz.
- **Practice**: Building a binary classifier for the Iris dataset.
- **Takeaway**: Expressivity vs Trainability.

#### Session 8: Lab 23 - Quantum Gradients & Training
**Thursday, March 5**
- **Theory**: Parameter-Shift Rule, Finite Difference, Vanishing Gradients (Barren Plateaus).
- **Practice**: Visualizing loss landscapes, comparing optimization methods (Adam vs QNG).
- **Takeaway**: Why QNN training is hard and how to fix it.

#### Session 9: Lab 24 - Quantum Kernels for Molecules
**Friday, March 6**
- **Theory**: Quantum Kernel Estimation, Support Vector Machines (SVM).
- **Practice**: Classifying molecular data using `qml.kernels` and `qiskit-machine-learning`.
- **Takeaway**: Infinite-dimensional feature spaces.

#### Session 10: Lab 25 - Critical Reflection & Project Launch
**Saturday, March 7**
- **Theory**: Hype Cycle, Realistic vs Optimistic views, Project scoping.
- **Practice**: Analyzing a "Quantum Advantage" paper, picking a Week 3 project.
- **Takeaway**: Critical thinking in QML.

---

### Phase 3: Advanced Topics & Final Projects (Week 3: March 10-14, 2026)
*(Labs 31-35)*

#### Session 11: Lab 31 - Materials Discovery
- **Topic**: Active Learning with QML.
- **Goal**: Optimize molecular properties using Bayesian Optimization.

#### Session 12: Lab 32 - Project Setup
- **Topic**: Group formation, topic selection.
- **Goal**: Finalize project proposal.

#### Session 13: Lab 33 - Implementation
- **Topic**: Coding and training.
- **Goal**: A working prototype.

#### Session 14: Lab 34 - Evaluation
- **Topic**: Metrics, ablation studies.
- **Goal**: Validating results.

#### Session 15: Lab 35 - Group Presentations
- **Topic**: Oral defense.
- **Goal**: Communicating science.

---

### Pedagogical guidelines (BMAD Approach)
All notebooks and assignments follow the **BMAD** principles (Brief, Meaningful, Actionable, Direct) and explicit pedagogical rules:
1. **Pre-code explanations**: Emphasize text-based properties of quantum gates before code cells.
2. **Post-code interpretations**: Discuss obtained results immediately.
3. **Quizzes**: A minimum of 5 interactive quizzes per notebook (Concept Check, Application, Critical Thinking).
4. **Formatting**: Consistent use of `nbgrader` metadata and tags.

---

## Assessment details

### Assessment framework (AIMS Standard)

#### Assessment components

##### 1. Weekly assignments (60% of final grade)
- **Week 1 (20%)**: Labs 11-15 & Theory questions.
- **Week 2 (20%)**: Labs 21-25 & Mini-project.
- **Week 3 (20%)**: Group Project (Report + Presentation).

##### 2. Weekly quizzes (30% of final grade)
- 3 Quizzes (10% each).

##### 3. Participation (10%)
- In-class engagement.

---

## Appendices

### Appendix A: Lab index & Time tracking

| Lab # | Topic | Framework | Difficulty | Session |
|-------|-------|-----------|------------|---------|
| **01** | Qiskit 1-Qubit | Qiskit | Beginner | 0 |
| **02** | Qiskit 2-Qubit | Qiskit | Beginner | 0 |
| **11** | Qiskit Setup | Qiskit | Beginner | 1 |
| **12** | Simulators | Qiskit | Beginner | 2 |
| **13** | PennyLane Basics | PennyLane | Beginner | 3 |
| **14** | Hybrid Models | PennyLane | Intermediate | 4 |
| **15** | Framework Comparison | Both | Intermediate | 5 |
| **21** | Data Encoding | PennyLane | Intermediate | 6 |
| **22** | QNNs | PennyLane | Intermediate | 7 |
| **23** | Quantum Gradients | PennyLane | Advanced | 8 |
| **24** | Quantum Kernels | Qiskit/PL | Advanced | 9 |
| **25** | Critical Reflection | Hybrid | Advanced | 10 |
| **31** | Materials Discovery | PennyLane | Advanced | 11 |
| **32** | Project Setup | Choice | Advanced | 12 |
| **33** | Implementation | Choice | Advanced | 13 |
| **34** | Evaluation | Choice | Advanced | 14 |
| **35** | Presentations | Choice | Advanced | 15 |

**Total Labs**: 17 (Streamlined from 36)
**Rationale**: Deeper focus per lab rather than many small labs.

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

### Automated assessment (nbgrader)

**Note**: To streamline grading for the large number of practical labs, we utilize `nbgrader`. This allows "anyone" (tutors, TAs) to grade assignments consistently.

#### 1. Installation & setup
For instructors/tutors:
```bash
pip install nbgrader
jupyter nbextension install --sys-prefix --py nbgrader
jupyter nbextension enable --sys-prefix --py nbgrader
jupyter serverextension enable --sys-prefix --py nbgrader
```

#### 2. Workflow for tutors
1.  **Generate assignment**: Create the "Source" version with solutions.
2.  **Release**: Use `nbgrader generate_assignment` to create the student version (solutions hidden).
3.  **Collect**: Gather student submissions (via LMS or email).
4.  **Autograde**: Run `nbgrader autograde` to execute tests.
5.  **Manual feedback**: Use the Formgrader interface for manual comments.
6.  **Export**: Generate CSV of grades.

#### 3. Student guidelines
- Do **not** change the file name or cell metadata.
- Write your solution between `### BEGIN SOLUTION` and `### END SOLUTION` tags (if visible) or in the designated cells.
- Run all cells to verify your code passes the visible `assert` tests before submitting.

### Document control

**Course author**: S. G. Nana Engo  
**Academic Director**: Daniel Duviol Tcheutia  
**Institution**: AIMS Cameroon, Quantum Science Stream  
**Version**: **V260224** (February 24, 2026) - Updated Lab structure, added BMAD reference, and integrated Week 0.
