# Week 2 Pedagogical Resources: Quantum Machine Learning Fundamentals

## Course Information
- **Course**: Quantum Machine Learning in the Physical Sciences
- **Week**: 2 (March 3-7, 2026)
- **Theme**: "Quantum Machine Learning - From encoding to kernels"
- **Framework distribution**: 70% PennyLane, 30% Qiskit
- **Target students**: 7 AIMS Quantum Science Stream students
- **Prerequisites**: Week 1 completion (Qiskit/PennyLane basics, VQE, hybrid models)

## Week 2 Learning Objectives

By the end of Week 2, students will be able to:
1. Encode classical data into quantum states using multiple strategies
2. Design and train quantum neural networks (QNNs) with PennyLane
3. Understand quantum gradient computation and training challenges
4. Implement quantum kernels for molecular datasets
5. Critically evaluate quantum advantages and limitations

---

## Session Breakdown

### Session 6: Quantum Data Encoding & Feature Maps (Tuesday, Mar 3)
**Learning Objectives**:
- Understand how classical data is encoded into quantum states
- Implement angle, amplitude, and basis encoding
- Design quantum feature maps for different data types
- Compare encoding strategies for molecular data

**Framework**: PennyLane (80%), Qiskit (20%)

**Detailed Resources**:
- [Data-reuploading classifier](https://pennylane.ai/qml/demos/tutorial_data_reuploading_classifier)
- [Variational classifier](https://pennylane.ai/qml/demos/tutorial_variational_classifier)
- [Embedding templates](https://docs.pennylane.ai/en/stable/introduction/templates.html#embeddings)
- [Qiskit feature maps](https://quantum.cloud.ibm.com/lab/docs/guides/feature-maps-and-kernels)

**Lab Activities (Labs 10-12)**:
- Implement angle encoding for Iris dataset
- Implement amplitude encoding for MNIST  
- Design IQP feature map for molecular descriptors
- Compare expressivity of different encodings
- Analyse circuit depth vs data dimension

**Code Templates**:
```python
import pennylane as qml
import numpy as np

n_qubits = 4
dev = qml.device('default.qubit', wires=n_qubits)

# Angle encoding (Rotation encoding)
def angle_encoding(features, wires):
    """Encode features as rotation angles"""
    for i, wire in enumerate(wires):
        qml.RY(features[i], wires=wire)

# Amplitude encoding
def amplitude_encoding(features, wires):
    """Encode features as amplitudes (requires normalization)"""
    # Features must be normalized: ||features|| = 1
    qml.AmplitudeEmbedding(features, wires=wires, normalize=True, pad_with=0.0)

# IQP feature map (for molecular data)
def iqp_feature_map(features, wires, reps=2):
    """IQP-style feature map for structured data"""
    for _ in range(reps):
        # Hadamard layer
        for wire in wires:
            qml.Hadamard(wires=wire)
        # Encoding layer
        for i, wire in enumerate(wires):
            qml.RZ(features[i], wires=wire)
        # Entangling layer
        for i in range(len(wires)-1):
            qml.CZ(wires=[wires[i], wires[i+1]])

# Comparison
@qml.qnode(dev)
def circuit_with_encoding(features, encoding='angle'):
    if encoding == 'angle':
        angle_encoding(features, range(n_qubits))
    elif encoding == 'amplitude':
        amplitude_encoding(features, range(n_qubits))
    elif encoding == 'iqp':
        iqp_feature_map(features, range(n_qubits))
    return qml.expval(qml.PauliZ(0))
```

**Key Concepts**:
- Trade-offs: Circuit depth vs expressivity
- Data dimension vs qubit requirements
- Hardware compatibility of encodings

---

### Session 7: Quantum Neural Networks (QNNs) (Wednesday, Mar 4)
**Learning Objectives**:
- Design variational quantum circuits as ML models
- Train QNNs with gradient descent
- Integrate QNNs with PyTorch/JAX
- Understand expressibility vs trainability trade-offs

**Framework**: PennyLane (80%), PyTorch (20%)

**Detailed Resources**:
- [Quantum neural networks](https://pennylane.ai/qml/demos/tutorial_quantum_neural_nets)
- [PyTorch integration](https://pennylane.ai/qml/demos/tutorial_qnn_module_torch)
- [JAX integration](https://pennylane.ai/qml/demos/tutorial_How_to_optimize_QML_model_using_JAX_and_Optax)
- [Expressibility paper](https://arxiv.org/abs/1905.10876)

**Lab Activities (Labs 13-15)**:
- Build QNN for binary classification (Iris dataset)  
- Design hardware-efficient ansatz
- Hybrid quantum-classical model with PyTorch
- Compare circuit architectures (depth, entanglement patterns)
- Benchmark QNN vs classical NN

**Code Templates**:
```python
import pennylane as qml
import torch
import torch.nn as nn

n_qubits = 4
n_layers = 3
dev = qml.device('default.qubit', wires=n_qubits)

# Variational circuit (QNN)
@qml.qnode(dev, interface='torch')
def qnn_circuit(inputs, weights):
    # Encoding
    for i in range(n_qubits):
        qml.RY(inputs[i], wires=i)
    
    # Variational layers
    for layer in range(n_layers):
        # Rotation layer
        for i in range(n_qubits):
            qml.RY(weights[layer, i, 0], wires=i)
            qml.RX(weights[layer, i, 1], wires=i)
        # Entangling layer
        for i in range(n_qubits-1):
            qml.CNOT(wires=[i, i+1])
    
    return qml.expval(qml.PauliZ(0))

# Hybrid quantum-classical model
class HybridQNN(nn.Module):
    def __init__(self):
        super().__init__()
        # Classical pre-processing
        self.pre_net = nn.Linear(4, n_qubits)
        # Quantum layer
        weight_shapes = {'weights': (n_layers, n_qubits, 2)}
        self.qnn = qml.qnn.TorchLayer(qnn_circuit, weight_shapes)
        # Classical post-processing
        self.post_net = nn.Linear(1, 2)
    
    def forward(self, x):
        x = torch.tanh(self.pre_net(x))  # [-1, 1] for angle encoding
        x = self.qnn(x)
        x = self.post_net(x)
        return x

# Training
model = HybridQNN()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)
criterion = nn.CrossEntropyLoss()

for epoch in range(100):
    optimizer.zero_grad()
    outputs = model(X_train)
    loss = criterion(outputs, y_train)
    loss.backward()
    optimizer.step()
```

**Key Concepts**:
- Expressibility: Can the circuit represent the target function?
- Trainability: Can we find good parameters?
- Ansatz design principles
- Realistic expectations about QNN performance

---

### Session 8: Quantum Gradients & Training Challenges (Thursday, Mar 5)
**Learning Objectives**:
- Understand parameter-shift rule for quantum gradients
- Identify and mitigate barren plateaus
- Apply quantum-aware optimization strategies
- Debug training issues in quantum circuits

**Framework**: PennyLane (90%)

**Detailed Resources**:
- [Quantum gradients](https://pennylane.ai/topics/quantum-gradients)
- [Parameter-shift rule](https://pennylane.ai/qml/demos/tutorial_differentiation)
- [Barren plateaus](https://pennylane.ai/qml/demos/tutorial_barren_plateaus)
- [Quantum natural gradient](https://pennylane.ai/qml/demos/tutorial_quantum_natural_gradient)

**Lab Activities (Labs 16-18)**:
- Implement parameter-shift rule manually
- Compare finite-difference vs parameter-shift
- Detect barren plateaus in deep circuits
- Layer-wise training to avoid barren plateaus
- Quantum natural gradient optimization

**Code Templates**:
```python
import pennylane as qml

dev = qml.device('default.qubit', wires=2)

# Manual parameter-shift rule
@qml.qnode(dev)
def circuit(params):
    qml.RX(params[0], wires=0)
    qml.RY(params[1], wires=1)
    qml.CNOT(wires=[0, 1])
    return qml.expval(qml.PauliZ(0))

def parameter_shift_gradient(params, shift=np.pi/2):
    """Compute gradient using parameter-shift rule"""
    gradients = np.zeros_like(params)
    
    for i in range(len(params)):
        # Shift parameter up
        params_plus = params.copy()
        params_plus[i] += shift
        forward = circuit(params_plus)
        
        # Shift parameter down
        params_minus = params.copy()
        params_minus[i] -= shift
        backward = circuit(params_minus)
        
        # Gradient
        gradients[i] = (forward - backward) / 2
    
    return gradients

# Barren plateau detection
def check_barren_plateau(circuit_func, n_qubits, n_layers, n_samples=100):
    """Check if gradients vanish with depth"""
    grad_variances = []
    
    for depth in range(1, n_layers+1):
        grads = []
        for _ in range(n_samples):
            params = np.random.uniform(0, 2*np.pi, size=(depth, n_qubits, 2))
            grad = qml.grad(circuit_func)(params)
            grads.append(np.linalg.norm(grad))
        grad_variances.append(np.var(grads))
    
    return grad_variances

# Quantum Natural Gradient
opt = qml.QNGOptimizer(stepsize=0.01)
params = np.random.random((n_layers, n_qubits, 2))

for i in range(100):
    params = opt.step(lambda p: circuit(features, p), params)
```

**Key Concepts**:
- Why finite-difference fails for quantum circuits
- Parameter-shift rule is exact (not approximation!)
- Barren plateaus: gradient vanishes exponentially with depth
- Mitigation strategies: shallow circuits, layer-wise training, smart initialization

---

### Session 9: Quantum Kernels for Molecular Datasets (Friday, Mar 6)
**Learning Objectives**:
- Implement quantum kernel methods for molecules
- Compare quantum vs classical kernels
- Apply kernel alignment techniques
- Evaluate quantum advantage in small-data regime

**Framework**: PennyLane (60%), Qiskit Machine Learning (30%), scikit-learn (10%)

**Detailed Resources**:
- [Quantum kernels](https://pennylane.ai/qml/demos/tutorial_kernels_module)
- [Kernel alignment](https://pennylane.ai/qml/demos/tutorial_kernel_based_training)
- [Qiskit ML kernels](https://qiskit-community.github.io/qiskit-machine-learning/tutorials/03_quantum_kernel.html)
- [Quantum advantage in kernels](https://arxiv.org/abs/2105.02276)

**Lab Activities (Labs 19-21)**:
- Load molecular dataset (QM9 subset)
- Design quantum feature map for molecular descriptors
- Implement quantum kernel SVM
- Compare with classical RBF kernel
- Kernel alignment optimization
- Analyze when quantum kernels help

**Code Templates**:
```python
import pennylane as qml
from sklearn.svm import SVC
from sklearn.datasets import load_iris

n_qubits = 4
dev = qml.device('default.qubit', wires=n_qubits)

# Quantum feature map
def quantum_feature_map(x, wires, reps=2):
    """Feature map for molecular descriptors"""
    for _ in range(reps):
        for i, wire in enumerate(wires):
            qml.Hadamard(wires=wire)
            qml.RZ(x[i], wires=wire)
        for i in range(len(wires)-1):
            qml.CRZ(x[i] * x[i+1], wires=[wires[i], wires[i+1]])

# Quantum kernel circuit
@qml.qnode(dev)
def kernel_circuit(x1, x2):
    """Kernel k(x1, x2) = |<φ(x1)|φ(x2)>|²"""
    quantum_feature_map(x1, range(n_qubits))
    qml.adjoint(quantum_feature_map)(x2, range(n_qubits))
    return qml.probs(wires=range(n_qubits))

def quantum_kernel_matrix(X1, X2):
    """Compute kernel matrix"""
    return np.array([[kernel_circuit(x1, x2)[0] for x2 in X2] for x1 in X1])

# Load molecular data (e.g., QM9 subset for HOMO-LUMO gap prediction)
from rdkit import Chem
from rdkit.Chem import Descriptors

def get_molecular_features(smiles):
    """Extract molecular descriptors"""
    mol = Chem.MolFromSmiles(smiles)
    features = [
        Descriptors.MolWt(mol),
        Descriptors.NumHDonors(mol),
        Descriptors.NumHAcceptors(mol),
        Descriptors.TPSA(mol)
    ]
    return np.array(features)

# Train quantum kernel SVM
K_train = quantum_kernel_matrix(X_train, X_train)
K_test = quantum_kernel_matrix(X_test, X_train)

svm = SVC(kernel='precomputed')
svm.fit(K_train, y_train)
accuracy = svm.score(K_test, y_test)

print(f"Quantum kernel SVM accuracy: {accuracy:.3f}")

# Compare with classical kernel
from sklearn.kernel_ridge import KernelRidge
classical_model = KernelRidge(kernel='rbf')
classical_model.fit(X_train, y_train)
classical_acc = classical_model.score(X_test, y_test)

print(f"Classical kernel accuracy: {classical_acc:.3f}")
```

**Key Concepts**:
- Quantum kernels leverage Hilbert space geometry
- Advantage in small-data regime (100s of samples, not millions)
- Molecular datasets are often small → good fit for quantum
- Honest benchmarking is critical

---

### Session 10: Critical Reflection & QML Frontiers (Saturday, Mar 7)
**Learning Objectives**:
- Critically evaluate quantum advantages and limitations
- Understand scaling challenges with current hardware
- Explore cutting-edge QML research (QFT, symmetries)
- Synthesize Week 2 learning into coherent understanding

**Framework**: PennyLane (70%), Discussion (30%)

**Detailed Resources**:
- [QML challenges](https://pennylane.ai/blog/2022/08/what-quantum-machine-learning-can-and-cannot-do/)
- [Quantum Fourier Transform](https://pennylane.ai/qml/demos/tutorial_qft)
- [Equivariant QNNs](https://pennylane.ai/qml/demos/tutorial_equivariant_graph_embedding)
- [Nature review on QML](https://www.nature.com/articles/s41586-019-0980-2)

**Session Structure**:
- **Minutes 0-30**: **Quiz 2** (30 min) - Sessions 6-9 material
- **Minutes 30-45**: Break
- **Minutes 45-90**: Critical reflection workshop
  - When does quantum help? When doesn't it?
  - Barren plateaus, hardware noise, scaling issues
  - Small-data vs big-data regimes
  - NISQ reality check
- **Minutes 90-120**: Research frontiers
  - Quantum Fourier Transform for ML
  - Geometric QML and symmetries
  - Group discussion on Week 3 projects

**Reflection Framework**:
```markdown
## When Quantum ML MAY Help:
1. ✓ Small datasets (100s-1000s samples)
2. ✓ Kernel methods (quantum feature spaces)
3. ✓ Structured/symmetric data
4. ✓ Quantum data (native quantum problems)

## When Quantum ML UNLIKELY to Help:
1. ✗ Big data (millions of samples)
2. ✗ Simple classical problems
3. ✗ Current NISQ hardware (noise, limited qubits)
4. ✗ If classical ML already works well

## Critical Questions:
- Did we actually see quantum advantage in our experiments?
- What were the circuit depths? (NISQ constraint)
- How did we handle noise?
- Was the comparison fair?
```

**Advanced Topic: Quantum Fourier Transform in ML**
```python
# QFT for periodicity detection
@qml.qnode(dev)
def qft_circuit(x):
    # Encode data
    for i in range(n_qubits):
        qml.RY(x[i], wires=i)
    
    # Apply QFT
    qml.QFT(wires=range(n_qubits))
    
    return qml.probs(wires=range(n_qubits))
```

**Quiz 2 Topics**:
- Data encoding strategies
- QNN architecture design  
-Parameter-shift rule
- Barren plateaus
- Quantum kernel methods

---

## Assignment 2 Details

- **Handout**: Friday, Mar 6 at 18:00
- **Due**: Sunday, Mar 9 at 23:59
- **Framework**: 70% PennyLane, 30% Qiskit/classical
- **Format**: LaTeX report + Jupyter notebooks
- **Expected effort**: 8-10 hours

**Assignment Structure** (5 parts):

### Part A: Data Encoding Comparison (20 points)
- Implement 3 encoding strategies (angle, amplitude, IQP)
- Apply to molecular dataset (provided)
- Compare circuit depth, expressivity, performance
- **Deliverable**: Code + analysis

### Part B: Train a QNN (25 points)
- Design QNN for molecular property prediction
- Integrate with PyTorch
- Training curves and convergence analysis
- **Deliverable**: Trained model + code

### Part C: Quantum Gradients (15 points)
- Implement parameter-shift rule
- Detect barren plateaus in your QNN
- Apply mitigation strategy
- **Deliverable**: Gradient analysis + plots

### Part D: Quantum Kernel for Molecules (25 points)
- Implement quantum kernel SVM
- Compare with classical kernel
- Test on molecular dataset (HOMO-LUMO gap)
- **Deliverable**: Performance comparison

### Part E: Critical Reflection (15 points)
- Did quantum provide advantage? Why/why not?
- Discuss NISQ limitations
- When would you recommend quantum ML?
- **Deliverable**: 2-page reflection

**Grading Rubric**:
- Implementation correctness (40%)
- Analysis and insights (30%)
- Code quality and documentation (20%)
- Critical thinking (10%)

---

## Software Requirements

```bash
# Core QML
pip install pennylane pennylane-qiskit
pip install qiskit qiskit-machine-learning

# ML integration
pip install torch torchvision jax jaxlib
pip install scikit-learn scipy

# Molecular data
pip install rdkit ase
pip install pennylane-qchem  # For quantum chemistry

# Visualization
pip install matplotlib seaborn plotly

# Jupyter
pip install jupyterlab ipywidgets
```

---

## Textbook References

1. **"Supervised Learning with Quantum Computers"** (Schuld & Petruccione, 2018)
   - Chapter 6: Quantum feature maps
   - Chapter 7: Training quantum circuits

2. **Key Papers**:
   - [QNN expressibility](https://doi.org/10.1038/s41467-019-13771-4)
   - [Barren plateaus](https://arxiv.org/abs/1803.11173)
   - [Quantum kernel advantage](https://arxiv.org/abs/2105.02276)
   - [PennyLane paper](https://arxiv.org/abs/1811.04968)

3. **PennyLane Documentation**:
   - [qml.kernels module](https://docs.pennylane.ai/en/stable/code/qml_kernels.html)
   - [qml.gradients module](https://docs.pennylane.ai/en/stable/code/qml_gradients.html)
   - [Embedding templates](https://docs.pennylane.ai/en/stable/introduction/templates.html#embeddings)

---

## Evening Tutorial Support

- **Tuesday**: Data encoding strategies, feature map design
- **Wednesday**: QNN debugging, PyTorch integration
- **Thursday**: Gradient computation, barren plateau mitigation
- **Friday**: Kernel methods, molecular datasets, Assignment 2 walkthrough

---

## Critical Pedagogical Notes

### Honest Messaging
Following PennyLane's philosophy, we emphasize **realistic expectations**:
> "After an initial period of optimism, it became clear that naive QNN designs face scalability issues and do not stand out in performance on near-term hardware."

### Learning Goals
Students should leave Week 2 understanding:
1. **How to do QML** (encoding, training, kernels)
2. **When quantum may help** (small data, kernels, quantum-native problems)
3. **Current limitations** (NISQ noise, barren plateaus, scaling)
4. **How to benchmark fairly** (compare apples to apples)

This prepares them for **informed research** in Week 3 projects.

---

**Document Information**  
- **Created**: February 7, 2026  
- **Course**: QML-PHY-2026  
- **Week**: 2 Pedagogical Resources (Refined per PennyLane QML)
- **Framework**: 70% PennyLane, 30% Qiskit  
- **Philosophy**: True quantum ML with realistic expectations
- **Last Updated**: February 7, 2026
