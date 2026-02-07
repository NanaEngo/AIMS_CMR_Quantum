# Week 1 pedagogical resources: Quantum framework foundation

## Course information
- **Course**: Quantum Machine Learning in the Physical Sciences
- **Week**: 1 (February 23-28, 2026)
- **Theme**: "Learning to walk before running - PennyLane-first approach"
- **Framework distribution**: 60% PennyLane, 40% Qiskit
- **Target students**: 7 AIMS Quantum Science Stream students
- **Prerequisites**: Basic Python programming, linear algebra, introductory quantum mechanics

## Week 1 learning objectives
By the end of Week 1, students will be able to:
1. Install and configure Qiskit and PennyLane
2. Build and execute basic quantum circuits
3. Understand simulator vs. real hardware execution
4. Create hybrid quantum-classical models
5. Implement Variational Quantum Eigensolver (VQE)
6. Compare Qiskit and PennyLane for the same algorithm

## Session breakdown

### Session 1: Qiskit basics - Installation & first circuits (Monday, Feb 23)
**Learning objectives**:
- Install Qiskit 2.3+ and configure quantum computing environment
- Understand quantum circuit model and Qiskit primitives paradigm
- Build and visualize first quantum circuits using Qiskit 2.3+

**Framework**: Qiskit (100%)

**Detailed resources**:
- [Qiskit installation guide](https://quantum.cloud.ibm.com/docs/guides/install-qiskit)
- [Qiskit documentation - Build circuits](https://quantum.cloud.ibm.com/docs/guides/build-circuit)
- [Qiskit documentation - Circuit library](https://quantum.cloud.ibm.com/docs/guides/circuit-library)
- [Qiskit primitives overview](https://quantum.cloud.ibm.com/docs/guides/primitives)
- [Qiskit Runtime introduction](https://quantum.cloud.ibm.com/docs/guides/intro-to-qiskit-runtime)
- [Quantum circuit model overview](https://quantum.cloud.ibm.com/docs/guides/circuit-construction)

**Lab activities (Labs 1-2)**:
- Environment setup and verification for Qiskit 2.3+
- Create quantum circuits using `QuantumCircuit` (2-3 qubits)
- Apply X, H, CNOT gates
- Execute circuits using Sampler primitive
- Measure and visualize with `plot_distribution()`

**Code templates**:
```bash
pip install 'qiskit>=2.3.0' qiskit-aer qiskit-ibm-runtime
python -c "import qiskit; print(f'Qiskit version: {qiskit.__version__}')"
```

**Troubleshooting resources**:
- [Qiskit installation FAQ](https://quantum.cloud.ibm.com/docs/guides/install-qiskit)
- [Python environment setup guide](https://realpython.com/python-virtual-environments-a-practical-guide/)

### Session 2: Qiskit - Simulators vs. Real hardware (Tuesday, Feb 24)
**Learning objectives**:
- Execute circuits using Qiskit primitives (Sampler, Estimator)
- Understand noise models and their impact in Qiskit 2.3+
- Submit jobs using Qiskit Runtime

**Framework**: Qiskit (100%)

**Detailed resources**:
- [Qiskit primitives - Sampler and Estimator](https://quantum.cloud.ibm.com/docs/guides/primitives)
- [Qiskit Aer Simulators documentation](https://quantum.cloud.ibm.com/docs/guides/simulate-with-qiskit-aer)
- [Qiskit Runtime introduction](https://quantum.cloud.ibm.com/docs/guides/intro-to-qiskit-runtime)
- [Backend selection guide](https://quantum.cloud.ibm.com/docs/guides/backend-selection)
- [Noise model tutorial](https://quantum.cloud.ibm.com/docs/guides/noise)

**Lab activities (Lab 3)**:
- Execute circuits using Sampler primitive with different backends
- Compare exact simulation vs shot-based simulation
- Add noise models using `qiskit_aer.noise`
- Submit jobs to IBM Quantum using Qiskit Runtime
- Understand session-based execution for efficient job submission

### Session 3: PennyLane basics & quantum nodes (Wednesday, Feb 25)
**Learning objectives**:
- Install PennyLane and understand its differentiable programming paradigm
- Create quantum nodes (QNodes) as trainable functions
- Compute gradients of quantum circuits

**Framework**: PennyLane (100%)

**Detailed resources**:
- [PennyLane installation guide](https://pennylane.ai/install)
- [PennyLane Codebook module 1](https://pennylane.ai/codebook) (Pre-course requirement)
- [PennyLane quick start](https://pennylane.readthedocs.io/en/stable/introduction/quick_start.html)
- [PennyLane QNode tutorial](https://pennylane.readthedocs.io/en/stable/introduction/interfaces.html)
- [PennyLane gradients documentation](https://pennylane.readthedocs.io/en/stable/introduction/operations.html#gradients)

**Lab activities (Labs 4-5)**:
- PennyLane installation and first QNode
- Parameterized circuits with RX, RY, RZ gates
- Gradient computation with autograd
- Optimization loop implementation

**Code templates**:
```bash
pip install pennylane pennylane-qiskit pennylane-lightning
```

### Session 4: Hybrid quantum-classical models (Thursday, Feb 26)
**Learning objectives**:
- Integrate quantum nodes with classical neural networks
- Implement data encoding strategies (angle, amplitude)
- Build end-to-end hybrid models

**Framework**: PennyLane (100%)

**Detailed resources**:
- [PennyLane Hybrid models tutorial](https://pennylane.readthedocs.io/en/stable/introduction/interfaces.html)
- [Data encoding methods in QML](https://pennylane.ai/qml/glossary/feature_maps.html)
- [PennyLane + PyTorch integration](https://pennylane.readthedocs.io/en/stable/integrations/pytorch.html)
- [PennyLane + TensorFlow integration](https://pennylane.readthedocs.io/en/stable/integrations/tensorflow.html)
- [Hybrid Quantum-Classical Neural Networks](https://pennylane.ai/qml/demos/tutorial_hybrid_grad_desc.html)

**Lab activities (Lab 6)**:
- Quantum layer + classical dense layer implementation
- Torch/TensorFlow integration
- Training on toy dataset

### Session 5: Framework comparison & VQE (Friday, Feb 27)
**Learning objectives**:
- Compare Qiskit 2.3+ and PennyLane for same algorithm
- Implement circuit optimization techniques with Qiskit 2.3+
- Understand resource estimation using Qiskit primitives

**Framework**: Both (50% each)

**Detailed resources**:
- [VQE with Qiskit algorithms](https://quantum.cloud.ibm.com/docs/guides/vqe)
- [VQE in PennyLane - Tutorial](https://pennylane.readthedocs.io/en/stable/demonstrations/vqe.html)
- [PennyLane Qiskit plugin documentation](https://docs.pennylane.ai/projects/qiskit/)
- [Circuit optimization with Qiskit](https://quantum.cloud.ibm.com/docs/guides/optimize-circuits)
- [Qiskit Transpiler Service](https://quantum.cloud.ibm.com/docs/guides/transpiler)
- [Resource Estimation guide](https://quantum.cloud.ibm.com/docs/guides/resources-estimation)

**Lab activities (Labs 7-9)**:
- Same VQE problem in both frameworks
- Qiskit implementation using Estimator primitive
- Performance metrics comparison (execution time, accuracy)
- Qiskit transpiler optimization vs PennyLane optimization
- Manual optimization strategies
- Resource estimation using Qiskit tools

**Quiz 1**: 45 minutes covering Sessions 1-5 material

## Assignment 1 details
- **Handout**: Thursday, Feb 26 at 18:00
- **Due**: Sunday, Mar 2 at 23:59
- **Framework focus**: 60% PennyLane, 40% Qiskit
- **Topics**: PennyLane quantum nodes, hybrid models, Qiskit hardware basics, framework comparison
- **Format**: LaTeX-typed, individual work
- **Expected effort**: 6-8 hours

## Textbook and document references

### Primary references
1. **"Machine Learning in Quantum Sciences"** (Cambridge, 2025)
   - File: `Machine Learning in Quantum Sciences_Full2025.pdf`
   - Relevant chapters: Introduction to quantum computing, QML fundamentals

2. **"Modern Applications of Machine Learning in Quantum Sciences"**
   - Authors: Dawid, Anna, et al.
   - arXiv preprint: arXiv:2204.04198 (2022)
   - File: `Machine Learning in Quantum Sciences_Full2025.pdf`

3. **"Quantum Computation and Quantum Information"** (Nielsen & Chuang)
   - Chapter 4: Quantum Circuits
   - Chapter 10: Quantum Algorithms

### Supplementary references
4. **"Hands-On Machine Learning"** (Géron)
   - Chapter 10: Introduction to Artificial Neural Networks
   - Chapter 14: Recurrent Neural Networks

5. **IBM Quantum Learning Platform** (Online)
   - [IBM Quantum Learning Homepage](https://quantum.cloud.ibm.com/learning)
   - [Quantum Computing Fundamentals Course](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information)
   - [Qiskit SDK Tutorials](https://quantum.cloud.ibm.com/docs/en/tutorials)
   - [Qiskit Tools](https://quantum.cloud.ibm.com/docs/en/guides/tools-intro)
   - [Various Modules](https://quantum.cloud.ibm.com/learning/en/modules)

6. **PennyLane QML Demos** (Online)
   - [PennyLane QML Demos](https://pennylane.ai/qml/demos/)
   - Over 100 practical examples of quantum machine learning

## Online resources and tutorials

### Qiskit resources (2.3+)
- [Qiskit Documentation](https://quantum.cloud.ibm.com/docs)
- [Qiskit Learning Tutorials](https://quantum.cloud.ibm.com/learning)
- [Qiskit Machine Learning](https://quantum.cloud.ibm.com/docs/machine-learning)
- [Qiskit Algorithms](https://quantum.cloud.ibm.com/docs/algorithms)
- [Qiskit Runtime](https://quantum.cloud.ibm.com/docs/guides/intro-to-qiskit-runtime)
- [IBM Quantum Learning Platform](https://quantum.cloud.ibm.com/learning/en)

### PennyLane resources
- [PennyLane Documentation](https://pennylane.readthedocs.io/)
- [PennyLane Codebook](https://pennylane.ai/codebook)
- [PennyLane QML Demos](https://pennylane.ai/qml/demos/)
- [PennyLane Forum](https://discuss.pennylane.ai/)

### General Quantum ML resources
- [QOSF Tutorials](https://github.com/qosf/tutorials)
- [Quantum Machine Learning in the NISQ era](https://arxiv.org/abs/2012.11922)
- [Supervised learning with quantum computers](https://arxiv.org/abs/2106.08811)

## Software installation requirements

### For Week 1 (Before session 1)
```bash
# PennyLane Framework (Primary for QML)
pip install pennylane==0.35.1
pip install pennylane-qiskit      # For Qiskit backend integration
pip install pennylane-lightning   # High-performance C++ simulator

# Qiskit Framework 2.3+ (Secondary, for quantum chemistry & hardware)
pip install qiskit>=2.3.0         # Core Qiskit SDK
pip install qiskit-ibm-runtime    # IBM Quantum Runtime (primitives)
pip install qiskit-aer            # High-performance simulators
pip install qiskit-machine-learning # QML algorithms
pip install qiskit-algorithms     # VQE, QAOA, etc.

# Classical ML & Scientific Computing
pip install numpy scipy scikit-learn pandas matplotlib seaborn
pip install torch                 # For hybrid models (PyTorch)

# Development Tools
pip install jupyter notebook jupyterlab
pip install tqdm tensorboard      # Training visualization
```

## Qiskit 2.3+ code examples

### Basic circuit execution with sampler primitive

```python
from qiskit import QuantumCircuit
from qiskit.primitives import Sampler
from qiskit.visualization import plot_distribution

# Create a simple Bell state circuit
circuit = QuantumCircuit(2, 2)
circuit.h(0)
circuit.cx(0, 1)
circuit.measure([0, 1], [0, 1])

# Execute using Sampler primitive (Qiskit 2.3+ paradigm)
sampler = Sampler()
job = sampler.run(circuit, shots=1000)
result = job.result()

# Visualize results
plot_distribution(result.quasi_dists[0])
```

### Using Qiskit runtime for hardware execution

```python
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
from qiskit import QuantumCircuit

# Initialize Runtime service
service = QiskitRuntimeService(channel='ibm_quantum')

# Select backend
backend = service.least_busy(operational=True, simulator=False)

# Create circuit
circuit = QuantumCircuit(2)
circuit.h(0)
circuit.cx(0, 1)
circuit.measure_all()

# Execute on hardware using Runtime
with SamplerV2(backend) as sampler:
    job = sampler.run([circuit], shots=1000)
    result = job.result()
    print(f"Job completed on {backend.name}")
```

### VQE with Qiskit 2.3+ Estimator primitive

```python
from qiskit_algorithms import VQE
from qiskit_algorithms.optimizers import COBYLA
from qiskit.circuit.library import TwoLocal
from qiskit.primitives import Estimator
from qiskit.quantum_info import SparsePauliOp

# Define Hamiltonian
hamiltonian = SparsePauliOp.from_list([
    ("II", -1.052373245772859),
    ("IZ", 0.39793742484318045),
    ("ZI", -0.39793742484318045),
    ("ZZ", -0.01128010425623538),
    ("XX", 0.18093119978423156)
])

# Create ansatz circuit
ansatz = TwoLocal(hamiltonian.num_qubits, "ry", "cz", reps=2)

# Initialize VQE with Estimator primitive
estimator = Estimator()
vqe = VQE(estimator, ansatz, COBYLA(maxiter=100))

# Run VQE
result = vqe.compute_minimum_eigenvalue(hamiltonian)
print(f"Ground state energy: {result.eigenvalue}")
```

## Evening tutorial support

### Week 1 tutorial topics
- **Tuesday**: Qiskit installation troubleshooting, grading tool setup
- **Thursday**: PennyLane gradients and optimization, assignment 1 review
- **Friday**: Grading rubric walkthrough, peer assessment training

### Tutorial format
- First hour: Review of difficult concepts from lectures
- Second hour: Problem-solving and assignment help
- Interactive, student-driven questions

## Assessment resources

### Grading Tools Integration
- **Automated Assessment**: nbgrader for automatic grading of coding exercises
- **Interactive Feedback**: Jupyter widgets for real-time assessment during execution
- **Progressive Rubrics**: Detailed criteria for code quality, documentation, and analysis
- **Peer Review System**: Collaborative assessment framework

### Quiz 1 preparation
- [Qiskit Fundamentals Quiz](https://learning.quantum.ibm.com/)
- [PennyLane Basic Concepts Review](https://pennylane.ai/quiz/)
- Practice problems on quantum gates, circuits, and QNode concepts

### Assignment 1 Grading Rubric
- **Framework Implementation**: Correct use of PennyLane and Qiskit (40%)
- **Code Quality**: Syntax, efficiency, and best practices (25%)
- **Documentation**: Clarity of comments and explanations (20%)
- **Results Analysis**: Accuracy of outputs and visualizations (15%)

### Assignment 1 template
- LaTeX template with clear sections for each framework comparison
- Grading rubric with criteria for code quality, documentation, and analysis
- Sample solution structure for reference
- Automated grading checklist for instructors

## Grading and assessment tools

### Automated Grading Integration
- **Jupyter Notebook Grading**: Implement nbgrader for automatic assessment of coding exercises
- **Interactive Quizzes**: Use Jupyter widgets for real-time feedback during notebook execution
- **Rubric-Based Grading**: Create detailed grading rubrics for both code quality and conceptual understanding
- **Peer Assessment**: Integrate peer review systems for collaborative learning and assessment

### Progress Tracking and Feedback
- **Progress Monitoring**: Implement tracking systems to monitor student progress through the quantum curriculum
- **Immediate Feedback**: Provide constructive feedback through inline comments and automated test results
- **Late Submission Policies**: Establish clear policies for late assignments with grace periods and penalties
- **Plagiarism Detection**: Use tools like MOSS (Measure of Software Similarity) for code plagiarism detection

### Assessment Resources
- **Quiz Preparation**: [Qiskit Fundamentals Quiz](https://learning.quantum.ibm.com/)
- **Review Materials**: [PennyLane Basic Concepts Review](https://pennylane.ai/quiz/)
- **Practice Problems**: Focus on quantum gates, circuits, and QNode concepts

### Assignment Grading Criteria
- **Code Quality**: Syntax correctness, efficiency, and best practices
- **Documentation**: Clarity of comments and explanations
- **Results**: Accuracy of outputs and visualizations
- **Creativity**: Innovative approaches to problem-solving

## Troubleshooting and support resources

### Common issues and solutions
- **Installation Issues**: [Qiskit Installation Guide](https://quantum.cloud.ibm.com/docs/guides/install-qiskit), [PennyLane Installation Guide](https://pennylane.ai/install)
- **Quantum Circuit Errors**: [Qiskit Error Mitigation Guide](https://quantum.cloud.ibm.com/docs/guides/error-mitigation)
- **Primitives Execution Issues**: [Qiskit Primitives Guide](https://quantum.cloud.ibm.com/docs/guides/primitives)
- **Gradient Computation Problems**: [PennyLane Gradient Tutorial](https://pennylane.readthedocs.io/en/stable/introduction/operations.html#gradients)

### Community support
- [Qiskit Slack](https://qiskit.slack.com/)
- [PennyLane Forum](https://discuss.pennylane.ai/)
- [IBM Quantum Community](https://community.qiskit.org/)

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

---
**Document information**  
- **Created**: January 31, 2026  
- **Course**: QML-PHY-2025  
- **Week**: 1 Pedagogical resources