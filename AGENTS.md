# AIMS Quantum Sciences - Course programme

## Course overview

This repository contains teaching resources for the **AIMS (African Institute for Mathematical Sciences) Quantum Sciences Master's programme** for the academic year 2025-2026. The programme comprises two complementary courses:

1. **Quantum curriculum** - Fundamental and advanced quantum mechanics, quantum computing, and quantum information theory
2. **Machine Learning in the Physical Sciences** - Applications of machine learning in quantum sciences and quantum machine learning

### Programme outline
- **Total duration**: 30 hours of instruction + 30 hours of tutorials over 3 weeks
- **Format**: 2 hours per day of instruction with additional tutorial sessions
- **Target students**: 7 students in the Quantum Sciences course
- **Location**: AIMS Limbe, Cameroon

### Instructors
- **S. G. Nana Engo**: serge.nana-engo@facsciences-uy1.cm
  - Department of Physics, Faculty of Science, University of Yaounde I
- **Abraham PONRA**: abraham.ponra@aims-cameroon.org
  - Tutor | AIMS-Cameroon
- **Anicet Kammogne Djoum Nana**: anicet.kammogne@aims-cameroon.org
  - Tutor | AIMS-Cameroon

---

## Primary references

### Core textbook
**Machine Learning in Quantum Sciences** (Cambridge University Press, 2025)
- Authors: Multiple contributors
- ISBN: 9781009504942
- DOI: https://doi.org/10.1017/9781009504942
- File: `Machine Learning in Quantum Sciences_Full2025.pdf`

### Key research paper
**Modern Applications of Machine Learning in Quantum Sciences**
- Authors: Dawid, Anna, et al.
- arXiv preprint: arXiv:2204.04198 (2022)
- File: `Machine Learning in Quantum Sciences_Full2025.pdf`

---

## Course 1: Quantum curriculum

### Part A: Fundamental concepts - Quantum Physics

#### Chapter 1: Algebra of Quantum Physics
1.1 State vectors and Hilbert space
   - "Ket" as state vector
   - "State bra" and inner product
1.2 Operators and observables
   - Operators and eigenstates
   - Outer products and expectation values
1.3 Set of common eigenkets of an operator
1.4 Eigen-kets as base kets and matrix representations
   - Eigenkets as base kets and linear combinations
   - Matrix representations of kets, bras, and operators
1.5 Measurements: principles, expectation value, and compatible observables
   - Principle of measurement
   - Expectation of operators
   - Compatible observables and commutation relations
1.6 Change of representation (or base kets)
   - Transformation operator and transformation matrix
   - Trace of an operator and diagonalization
   - Unitary transformation

#### Chapter 2: State functions in position and momentum spaces
2.1 Position kets, position-space wavefunction, and expectations
   - Position kets and position-space wavefunction
   - Expectation values in position representation
   - Momentum operator in position space
2.2 Momentum ket, momentum-space wavefunction
   - Momentum ket and momentum-space wavefunction
   - Momentum-space wavefunction in position representation

#### Chapter 3: Gaussian state functions
3.1 Gaussian state functions
   - Characteristic features of Gaussian functions
   - Plane wave with Gaussian modulation
   - Gaussian state function
3.2 Expectations of position and functions of position operators
3.3 Gaussian state function in momentum space
   - Expectations of momentum and functions of momentum operator
3.4 Heisenberg inequality theorem 

### Part B: Advanced Quantum Physics

#### Chapter 1: The probabilistic nature of Quantum Physics
1.1 Classical versus quantum physics
1.2 Probability theory
1.3 Statistics
   - Probability function
   - Probability density function
1.4 Probabilities in quantum physics
1.5 Advanced statistics
   - Expectation values
   - Variances and standard deviations
1.6 Expectation values and variances in quantum physics
   - Positions
   - Momenta
   - The inequality theorem
1.7 The generalized inequality theorem
1.8 The double-slit experiment

#### Chapter 2: Particular solutions to the Schrödinger equation
2.1 The infinite square well - stationary solutions
   - Trick for evaluating sines and cosines
   - Proof of Euler's formula
2.2 The free particle
2.3 The "magic" of measurement in the infinite square well
2.4 The free particle revisited
2.5 Bound states versus scattering states
2.6 The finite square well
   - Bound states
   - Scattering states

#### Chapter 3: From atoms to the stars
3.1 The Schrödinger equation in three dimensions
   - Cartesian coordinates
   - Spherical coordinates
3.2 The angular equation
   - Normalization
3.3 The radial equation
3.4 The hydrogen atom
3.5 Introduction to astrophysical spectroscopy

### Part C: Fundamental concepts of quantum information

1. **Postulates of quantum physics**
   - Preparation of a system in a state
   - Transformation of the state
   - Measurement

2. **Mathematical formalism**
   - 2.1 Important concepts
     - Inner product (Dirac formalism)
     - Norm (Dirac formalism)
     - Properties of inner product and norm
     - Completeness of Hilbert space
   - 2.2 Orthonormal basis (ONB)
   - 2.3 Dual correspondence
   - 2.4 Linear operators
   - 2.5 Outer product
   - 2.6 Dyadic representation of operators
   - 2.7 Adjoint operator
   - 2.8 Trace
   - 2.9 Spectral decomposition
     - Normal operators
     - Functions of operators
     - Self-adjoint operators
     - Unitary operators
     - Positive and projection operators
   - 2.10 Various representations
     - Analogy to complex numbers
     - Bi-orthogonal representation
   - 2.11 Operator basis
   - 2.12 State tomography
     - State tomography
     - State tomography of mixed states
   - 2.13 Heisenberg picture of dynamics
     - The Heisenberg equations of motion

3. **Two-level systems**
   - 3.1 Pauli operators (index-free representation)
   - 3.2 Mixed states
   - 3.3 Bloch vector
     - Bloch vector of pure states
   - 3.4 Unitaries and Euler angles

### Part D: Quantum computing and programming

1. **Classical information theory**
   - Preliminaries
   - Gates universality
   - Classical circuits and complexity theory

2. **Classical error correction**
   - Preliminaries
   - Repetition and parity check codes
   - Linear codes
   - Cyclic codes
   - The [7, 4, 3] Hamming code

3. **Quantum circuits and their complexity**
   - Preliminaries
   - Universality of quantum gates
   - Quantum complexity classes
   - Reversible computation
   - The complexity class QMA

4. **The zoo of quantum algorithms I**
   - Deutsch's problem
   - The Deutsch-Jozsa problem
   - Relations among Deutsch-Jozsa, Bernstein-Vazirani, and Simon's problem
   - Quantum query complexity
   - Grover's search algorithm

5. **The zoo of quantum algorithms II**
   - Quantum period finding
   - Quantum Fourier transform
   - Quantum phase estimation
   - Factoring and phase estimation

6. **Noisy states and noisy dynamics**
   - Pure and mixed states
   - Geometry of the space of quantum states
   - Noisy dynamics and quantum channels
   - The Knill-Laflamme condition
   - Geometry of the space of quantum channels

7. **Elements of quantum graph theory**
   - Quantum graphs and their origin
   - Relation to confusability in communication theory
   - Quantum graphs from an algebraic perspective
   - Examples:
     - Single-qubit depolarizing channel
     - Single-qubit phase-damping channel
     - Single-qubit amplitude-damping channel
     - Two-qubit partial-dephasing channel

8. **Quantum error correction**
   - Shor's 9-qubit code
   - Stabilizer codes

9. **CSS and concatenation codes**
   - Binary symplectic representation
   - Qudit stabilizer codes
   - Calderbank-Shor-Steane (CSS) code
   - Concatenated quantum codes

### Part E: Quantum Machine Learning in Physical Sciences

**Expectations**: Training machines to learn physics and materials science
- Setting things up
- Working with machines
- Evaluating their results

---

## Course 2: Machine Learning in the Physical Sciences

### Reference Material
**Modern Applications of Machine Learning in Quantum Sciences**  
Dawid, Anna, et al., arXiv:2204.04198 (2022)

### Module 1: Introduction and applications of ML in classical physics problems
- Phase classification using Supervised and unsupervised learning
- Physics-informed neural networks (PINNs)
- Interpretability of machine learning models

### Module 2: Neural-Network quantum states
- **Variational methods**
  - Variational states with exact expectation values
  - Variational states with approximate expectation values
- **Representing the state function**
  - Restricted Boltzmann machines
  - Auto-regressive and recurrent neural networks
  - Capacity and entanglement
  - Implementing symmetries
  - Limitations
- **Applications**
  - Finding the ground state
  - Real-time evolution
  - Imaginary-time evolution
  - Fermionic systems
  - Classical simulation of quantum circuits
  - Open quantum systems
  - Quantum state tomography
  - Outlook and open problems

### Module 3: Quantum Machine Learning
- Introduction: What is quantum machine learning?
- Gate-based quantum computing
  - Ideal quantum computers
  - Noisy intermediate-scale quantum (NISQ) era
- Support vector machines with quantum kernels
- Variational approaches
- Parametrized quantum circuits for quantum machine learning
- Current experimental and theoretical limitations

---

## Course materials and resources

### Available documents
- **AIMS_Quantum_Summary.pdf** - Complete quantum curriculum outline
- **Draft curriculum Quantum Machine Learning.pdf** - ML in physical sciences course structure
- **Machine Learning in Quantum Sciences_Full2025.pdf** - Primary textbook
- **TeachingAtAIMS_CMR_24-25-f.pdf** - AIMS teaching guidelines

### Additional resources
- **Info.md** - Course logistics and administrative information
- **QML_Practical_Programme.md** - Detailed 30-hour practical course syllabus with session-by-session plans
- **Framework_Recommendation.md** - PennyLane vs Qiskit framework analysis and teaching strategy
- **AGENTS.md** - This programme document

## Detailed teaching programme

### QML practical programme
The **QML_Practical_Programme.md** document provides:
- **15 sessions × 2 hours** (30 total hours) detailed minute-by-minute plans
- **Framework strategy**: PennyLane-first (60-70%) with Qiskit integration (30-40%)
- **Weekly structure**: 3 weeks (Feb 23 - Mar 14, 2025) with specific dates
- **Assessment framework**: AIMS-standard with assignments, quizzes, and group project
- **Pedagogical notes**: Active learning strategies, board usage, tutor support
- **36 hands-on labs** with code examples and deliverables
- **Resource requirements**: Software installation, datasets, computational resources

### Framework recommendation
The **Framework_Recommendation.md** document provides:
- **Comparative analysis**: PennyLane vs Qiskit for QML teaching
- **Rationale**: Why PennyLane should be primary (learning curve, QML focus, hybrid models)
- **Distribution by week**: 60/40 Week 1, 70/30 Week 2, 50/50 Week 3 (student choice)
- **Implementation strategy**: Teaching approach and resource allocation
- **Action items**: Pre-course preparation for lecturer and students

### Lab numbering convention
All hands-on labs follow a consistent numbering convention based on the week they are assigned:
- **Week 0** (Pre-course, before Feb 23): `Lab0x` (e.g., Lab01, Lab02)
- **Week 1** (Feb 23-28, 2026): `Lab1x` (e.g., Lab11, Lab12, Lab15)
- **Week 2** (Mar 2-7, 2026): `Lab2x` (e.g., Lab21, Lab22)
- **Week 3** (Mar 9-14, 2026): `Lab3x` (e.g., Lab31, Lab32)

This convention makes it easy to identify when a lab should be completed and ensures proper sequencing of prerequisite knowledge.

---

## Learning objectives

### For quantum curriculum
Upon completion, students should be able to:
1. Explain core concepts of modern quantum chemistry methods: Hartree-Fock and Density Functional Theory (DFT)
2. Explain aspects of quantum chemistry software
3. Work with state-of-the-art quantum chemistry software to predict structures and explore potential energy surfaces
4. Interpret calculated results in terms of molecular orbitals and electronic structure models
5. Use quantum chemistry software to solve chemical problems computationally

### For Machine Learning in Physical Sciences
Upon completion, students should be able to:
1. **Master PennyLane framework**: Set up and execute quantum circuits using PennyLane's differentiable programming as the primary QML tool
2. **Apply Qiskit strategically**: Use Qiskit for quantum chemistry (Nature) and hardware access where it provides unique advantages
3. **Implement Quantum Machine Learning algorithms**: Build variational quantum circuits, quantum neural networks, and hybrid quantum-classical models
4. **Solve physics problems with QML**: Apply quantum machine learning to phase classification, quantum control, and materials science
5. **Design end-to-end pipelines**: Create complete QML workflows from data encoding to result analysis
6. **Present and defend work**: Communicate technical results orally and in writing (AIMS Week 3 group project)
7. **Collaborate effectively**: Work in teams to solve complex quantum machine learning challenges

**Framework strategy**: This course adopts a **PennyLane-first approach** (60-70% of instruction) with strategic Qiskit integration (30-40%) for quantum chemistry and hardware access.

---

## Course outline

### Chapter assessment and evaluation

### Assessment files

### Project work
Students will complete computational projects involving:
- Molecular structure modeling in first quantization
- Implementation of quantum algorithms
- Application of machine learning techniques to quantum problems

---

## Technical requirements

### Software environment
- **Python**: 3.12.12 (available in environment)
- **Jupyter Notebook/Lab**: For interactive tutorials
- **Quantum Chemistry Libraries**: PySCF, RDKit
- **Quantum Computing Frameworks**: 
  - **PennyLane** (Primary): 0.35.1 with Qiskit plugin
  - **Qiskit** (Secondary): 2.3+ with Nature, Algorithms, and Machine Learning
- **Machine Learning**: Standard ML libraries (NumPy, SciPy, scikit-learn, PyTorch)
- **Pre-course requirement**: Complete PennyLane Codebook Module 1

### Computational resources
- Access to classical high-performance computing for quantum chemistry simulations
- Optional: Access to quantum computing simulators and/or cloud quantum hardware

---

## Additional pedagogical considerations

### For cultural sensitivity
- Create safe learning environment that encourages questions
- Start with easier concepts to build confidence
- Use peer learning techniques to reduce intimidation

### For differentiated learning
- Provide extra problems for advanced students
- Offer refresher tutorials for those needing basic Python review
- Flexible pacing based on student comprehension levels

### For self-learning in notebooks
The notebooks should, as much as possible, enable self-learning. To this effect:
1. In text cells, recall properties of gates or circuits before each code cell with diagrams (figures) when possible
2. Comment/explain each line of code
3. Following each code cell, comment on the obtained results

### Active learning techniques
- Think-Pair-Share for conceptual questions
- Live coding with student suggestions
- Peer debugging sessions
- Gallery walks of student implementations

## Pedagogical guidelines for notebook development

To ensure high-quality, self-learning notebooks that meet the needs of our students, all notebook code must adhere to the following pedagogical principles:

### 1. Comprehensive code documentation
- **Every line of code must be commented and explained** in the surrounding text cells
- Provide clear explanations of what each code section accomplishes before writing the code
- Use natural language explanations to describe the purpose and functionality of code blocks
- Include mathematical explanations for quantum operations and their physical interpretations

### 2. Pre-code context and gate properties
- **Before each code cell, recall in text form the properties of quantum gates** that will be used in that cell
- Explain the mathematical representation and physical meaning of each gate
- Describe the effect of each gate on quantum states and provide intuitive explanations
- Include any relevant quantum mechanical principles or postulates that apply to the operations

### 3. Self-learning notebook structure
- **The notebook should be an autonomous learning document** that students can follow independently
- Provide clear objectives for each section and explain what students will learn
- Include visual aids (diagrams, figures, animations) when possible to illustrate concepts
- Add summary sections at the end of each major topic to reinforce learning
- Provide exercises and challenges that allow students to apply what they've learned

### 4. Step-by-step learning progression
- Begin with basic concepts and gradually increase complexity
- Provide clear connections between previous and subsequent topics
- Include review sections where appropriate to reinforce prior learning
- Offer multiple examples to demonstrate different aspects of each concept

### 5. Assessment and feedback
- Include formative assessment opportunities throughout the notebook
- Provide immediate feedback mechanisms where possible
- Include reflection questions to encourage metacognitive thinking
- Offer guidance on common mistakes and how to avoid them

### 6. Accessibility and inclusivity
- Use clear, jargon-free language where possible
- Provide alternative explanations for complex concepts
- Ensure all visual elements have proper alt-text descriptions
- Consider different learning styles and provide multiple representation methods

### 7. Technical implementation standards
- Ensure all code is properly formatted and follows Python best practices
- Include error handling and debugging tips
- Provide troubleshooting sections for common issues
- Include references to additional resources for deeper exploration

### 8. Integration with course objectives
- Align all notebook content with the weekly learning objectives
- Ensure each notebook supports the development of specific competencies
- Include connections to real-world applications of quantum computing
- Provide context for why each concept is important in the broader field

### 9. Quality assurance
- Review all notebooks for accuracy of quantum physics content
- Verify that code examples produce expected results
- Check that explanations are clear and accessible to students
- Ensure consistency in notation and terminology across all notebooks

### 10. Continuous improvement
- Collect student feedback on notebook effectiveness
- Update content based on student difficulties and misconceptions
- Incorporate new developments in quantum computing education
- Regularly review and update pedagogical approaches

### 11. Enhanced notebook features
- **Self-Assessment & Feedback**: 5 quizzes per lab with immediate feedback, interactive question prompts, and self-check questions throughout
- **Interactive Learning**: Circuit builder widgets, parameter optimization interfaces, quantum state visualizers, and real-time parameter tuning
- **Enhanced Reference Materials**: Quantum gates reference tables, mathematical derivations, performance comparison charts, and troubleshooting guides
- **Progressive Difficulty Levels**: Beginner-friendly explanations, advanced extensions for interested students, and challenge sections with increasing complexity
- **Real-World Applications**: Quantum chemistry examples, cryptography applications, optimization problems, and practical use cases

### 12. Grading and Assessment Tools
- **Automated Grading**: Implement Jupyter Notebook grading extensions like nbgrader for automatic assessment of coding exercises
- **Interactive Quizzes**: Use Jupyter widgets for real-time feedback during notebook execution
- **Rubric-Based Grading**: Create detailed grading rubrics for both code quality and conceptual understanding
- **Peer Assessment**: Integrate peer review systems for collaborative learning and assessment
- **Progress Tracking**: Implement tracking systems to monitor student progress through the quantum curriculum
- **Feedback Mechanisms**: Provide immediate, constructive feedback through inline comments and automated test results
- **Late Submission Policies**: Establish clear policies for late assignments with grace periods and penalties
- **Plagiarism Detection**: Use tools like MOSS (Measure of Software Similarity) for code plagiarism detection

### 13. Realistic Data Integration
- **Real-World Datasets**: Wherever possible, replace synthetic data (e.g., `make_circles`, `make_moons`) with realistic scientific datasets (e.g., QM9 for chemistry, CERN for high-energy physics)
- **Data preprocessing**: Teach students how to bridge the gap between raw scientific data (e.g., molecular coordinates) and quantum embedding inputs (e.g., Coulomb matrices, rotation angles)
- **Contextualization**: Explicitly explain *why* a specific dataset is relevant to the physical problem being solved

---

## Contact information

### Course instructors
- **S. G. Nana Engo**: serge.nana-engo@facsciences-uy1.cm
  - Department of Physics, Faculty of Science, University of Yaounde I
- **Abraham PONRA**: abraham.ponra@aims-cameroon.org
  - Tutor | AIMS-Cameroon
- **Anicet Kammogne Djoum Nana**: anicet.kammogne@aims-cameroon.org
  - Tutor | AIMS-Cameroon

### Programme administration
- **Institution**: African Institute for Mathematical Sciences (AIMS), Limbe, Cameroon
- **Academic year**: 2025-2026

---

**Document information**  
- **Last updated**: January 31, 2026
- **Maintained by**: iFlow CLI & Nana Engo
- **Version**: 3.0 (Complete programme with detailed syllabus and framework strategy)
