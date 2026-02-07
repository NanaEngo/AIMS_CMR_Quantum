# Week 3 Pedagogical Resources: Advanced Topics & Final Projects

## Course Information
- **Course**: Quantum Machine Learning in the Physical Sciences
- **Week**: 3 (March 10-14, 2026)
- **Theme**: "Integration and execution - Student framework choice"
- **Framework distribution**: 50% PennyLane, 50% Qiskit (student choice)
- **Target students**: 7 AIMS Quantum Science Stream students  
- **Prerequisites**: Weeks 1-2 completion (quantum frameworks, classical ML for physics, QML algorithms)

## Week 3 Learning Objectives

By the end of Week 3, students will be able to:
1. Design active learning loops for materials discovery
2. Execute end-to-end QML pipelines
3. Collaborate effectively in teams (2-3 students)
4. Present and defend work orally
5. Produce reproducible research artifacts

---

## Session Breakdown

### Session 11: Materials Discovery Pipeline (Tuesday, Mar 10)
**Learning Objectives**:
- Design active learning loops for materials discovery
- Implement Bayesian optimization with quantum models
- Build generative models for molecular design

**Framework**: PennyLane (70%), Qiskit (20%), Classical ML (10%)

**Detailed Resources**:
- [Active learning for materials](https://www.nature.com/articles/s41524-020-00406-3)
- [Bayesian optimization tutorial](https://arxiv.org/abs/1807.02811)
- [VAE for molecular design](https://pubs.acs.org/doi/10.1021/acscentsci.7b00572)
- [PennyLane optimization](https://pennylane.ai/qml/demos/tutorial_quantum_optimization.html)

**Lab Activities (Labs 25-27)**:
- Implement acquisition functions (Expected Improvement, UCB)
- Build active learning loop for property optimization
- Train VAE for molecule generation
- Case study: Catalyst discovery with QML

**Session Structure**:
- **Minutes 0-45**: **Quiz 3** (Comprehensive, covers Weeks 1-2)
- **Minutes 45-60**: Break
- **Minutes 60-90**: Active learning implementation
- **Minutes 90-120**: Case study and group formation discussion

**Code Templates**:
```python
import pennylane as qml
from sklearn.gaussian_process import GaussianProcessRegressor

# Active learning loop
def active_learning_loop(initial_data, n_iterations=10):
    X_train, y_train = initial_data
    
    for i in range(n_iterations):
        # 1. Fit surrogate model
        gp = GaussianProcessRegressor()
        gp.fit(X_train, y_train)
        
        # 2. Acquisition function
        x_next = acquisition_function(gp, X_candidates)
        
        # 3. Query (quantum simulation/experiment)
        y_next = quantum_simulation(x_next)
        
        # 4. Update training set
        X_train = np.vstack([X_train, x_next])
        y_train = np.append(y_train, y_next)
    
    return X_train, y_train

# VAE for molecules
class MolecularVAE(torch.nn.Module):
    def __init__(self, input_dim, latent_dim):
        super().__init__()
        self.encoder = nn.Sequential(
            nn.Linear(input_dim, 256),
            nn.ReLU(),
            nn.Linear(256, latent_dim * 2)
        )
        self.decoder = nn.Sequential(
            nn.Linear(latent_dim, 256),
            nn.ReLU(),
            nn.Linear(256, input_dim)
        )
```

**Quiz 3**: 45 minutes, comprehensive coverage of Weeks 1-2

---

### Session 12: Project Setup & Data Curation (Wednesday, Mar 11)
**Learning Objectives**:
- Define project scope and feasibility
- Curate and preprocess datasets
- Establish classical baselines
- Form effective teams

**Framework**: Student choice (based on project)

**Session Structure**:
- **Minutes 0-15**: Project ideation and guidelines
- **Minutes 15-45**: Group formation (2-3 students per group)
- **Minutes 45-60**: Break
- **Minutes 60-90**: Data preparation workshop
- **Minutes 90-120**: Architecture design presentations (2 min per group)

**Project Options** (students choose or propose own):

#### Option 1: Quantum Chemistry with VQE
- **Framework**: Qiskit (Qiskit Nature) or PennyLane
- **Dataset**: Small molecules (H₂, LiH, H₂O)
- **Goal**: Ground state energy prediction
- **Classical baseline**: Hartree-Fock, CCSD
- **Quantum advantage**: VQE for larger molecules

#### Option 2: Phase Classification Enhancement
- **Framework**: PennyLane + scikit-learn
- **Dataset**: 2D Ising model with disorder
- **Goal**: Classify quantum phases with QML
- **Classical baseline**: Random Forest, neural network
- **Quantum advantage**: Quantum kernel methods

#### Option 3: Optimization with Variational Algorithms
- **Framework**: PennyLane or Qiskit
- **Dataset**: Graph problems (TSP, MaxCut, scheduling)
- **Goal**: Solve optimization problems
- **Classical baseline**: Gurobi, simulated annealing
- **Quantum advantage**: QAOA or VQE-based approach

#### Option 4: Quantum Anomaly Detection
- **Framework**: PennyLane + PyTorch
- **Dataset**: Credit card fraud, network intrusion
- **Goal**: Detect outliers with quantum autoencoder
- **Classical baseline**: Isolation Forest, LOF
- **Quantum advantage**: Quantum feature spaces

#### Option 5: Time Series Prediction
- **Framework**: PennyLane + PyTorch/TensorFlow
- **Dataset**: Stock prices, climate data
- **Goal**: Quantum RNN/LSTM for forecasting
- **Classical baseline**: ARIMA, classical LSTM
- **Quantum advantage**: Quantum memory advantages

#### Option 6: Custom Project (Requires Approval)
- Students propose their own QML application
- Must have clear dataset, baseline, and quantum component
- Approval by end of Session 12

**Deliverables for Session 12**:
- Project proposal (1 page)
- Team composition
- Dataset identified and downloaded
- Classical baseline result

---

### Session 13: Model Implementation & Training (Thursday, Mar 12)
**Learning Objectives**:
- Implement quantum ML models
- Apply training strategies for quantum circuits
- Monitor training and detect issues
- Debug quantum programs effectively

**Framework**: Student choice

**Session Structure**:
- **Minutes 0-15**: Training strategies (learning rates, initialization)
- **Minutes 15-45**: Progress presentations (3 min per group)
- **Minutes 45-60**: Break
- **Minutes 60-120**: Implementation workshop (group work with support)

**Training Strategies**:

1. **Parameter Initialization**:
   - Xavier/Glorot for classical layers
   - Small random for quantum parameters
   - Layer-wise pretraining

2. **Learning Rate Schedules**:
   - Warm-up for first epochs
   - Cosine annealing
   - Reduce on plateau

3. **Gradient Issues**:
   - Barren plateau detection
   - Parameter-shift rule correctness
   - Gradient clipping

4. **Monitoring**:
   - Training/validation curves
   - Gradient magnitudes
   - Circuit depth vs performance

**Code Templates**:
```python
# Training loop with monitoring
def train_qml_model(model, train_loader, n_epochs=100):
    optimizer = torch.optim.Adam(model.parameters(), lr=0.01)
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, n_epochs)
    
    train_losses = []
    val_losses = []
    
    for epoch in range(n_epochs):
        # Training
        model.train()
        epoch_loss = 0
        for X_batch, y_batch in train_loader:
            optimizer.zero_grad()
            loss = mse_loss(model(X_batch), y_batch)
            loss.backward()
            
            # Gradient clipping
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            
            optimizer.zero_grad()
            epoch_loss += loss.item()
        
        train_losses.append(epoch_loss / len(train_loader))
        
        # Validation
        val_loss = evaluate(model, val_loader)
        val_losses.append(val_loss)
        
        scheduler.step()
        
        if epoch % 10 == 0:
            print(f"Epoch {epoch}: Train={train_losses[-1]:.4f}, Val={val_loss:.4f}")
    
    return train_losses, val_losses
```

**Deliverables for Session 13**:
- Working model implementation
- Training curves
- Initial results

---

### Session 14: Evaluation & Reproducibility (Friday, Mar 13)
**Learning Objectives**:
- Evaluate model performance rigorously
- Conduct ablation studies
- Create reproducible research artifacts
- Write technical reports

**Framework**: Student choice

**Session Structure**:
- **Minutes 0-15**: Evaluation metrics and statistical tests
- **Minutes 15-45**: Ablation study design
- **Minutes 45-60**: Break
- **Minutes 60-90**: Evaluation workshop
- **Minutes 90-120**: Reproducibility checklist and report preparation

**Evaluation Framework**:

1. **Performance Metrics**:
   - Accuracy, precision, recall, F1 (classification)
   - MAE, MSE, R² (regression)
   - Approximation ratio (optimization)

2. **Statistical Testing**:
   - Cross-validation (k-fold)
   - Bootstrap confidence intervals
   - Paired t-tests vs baselines

3. **Ablation Studies**:
   - Remove quantum layers → classical-only
   - Vary circuit depth (1, 2, 4, 8 layers)
   - Vary number of qubits
   - Different encodings (angle vs amplitude)

4. **Resource Analysis**:
   - Circuit depth and gate count
   - Training time
   - Number of quantum evaluations
   - Memory usage

**Reproducibility Checklist**:
- [ ] `requirements.txt` or `environment.yml`
- [ ] Random seeds fixed
- [ ] Dataset preparation scripts
- [ ] Model architecture documented
- [ ] Hyperparameters logged
- [ ] Results saved to files
- [ ] README with clear instructions

**Code Templates**:
```python
# Ablation study
def ablation_study(model, X_test, y_test):
    results = {}
    
    # Full model
    results['full_model'] = evaluate(model, X_test, y_test)
    
    # Remove quantum layers
    classical_model = remove_quantum_layers(model)
    results['classical_only'] = evaluate(classical_model, X_test, y_test)
    
    # Vary depth
    for depth in [1, 2, 4, 8]:
        shallow_model = create_model(depth=depth)
        train(shallow_model, X_train, y_train)
        results[f'depth_{depth}'] = evaluate(shallow_model, X_test, y_test)
    
    return results

# Statistical testing
from scipy import stats

def compare_models(results_quantum, results_classical, n_runs=10):
    # Paired t-test
    t_stat, p_value = stats.ttest_rel(results_quantum, results_classical)
    print(f"t-statistic: {t_stat:.4f}, p-value: {p_value:.4f}")
    
    if p_value < 0.05:
        print("Quantum model significantly better!")
    else:
        print("No significant difference")
```

**Report Structure** (8-10 pages, LaTeX):
1. **Introduction** (1 page)
   - Motivation and problem statement
   - Research question

2. **Background** (1-2 pages)
   - Relevant theory
   - Related work

3. **Methodology** (2-3 pages)
   - Dataset description
   - Model architecture
   - Training procedure
   - Hyperparameters

4. **Results** (2-3 pages)
   - Performance metrics
   - Comparison to baseline
   - Ablation studies
   - Visualizations

5. **Discussion** (1 page)
   - Interpretation of results
   - Quantum advantage (or lack thereof)
   - Limitations

6. **Conclusion** (0.5 pages)
   - Summary of findings
   - Future work

**Deliverables for Session 14**:
- Final results and analysis
- Complete report (draft)
- Presentation slides

---

### Session 15: Group Oral Presentations (Saturday, Mar 14)
**Learning Objectives**:
- Present technical work clearly and concisely
- Defend design decisions
- Answer questions under pressure
- Evaluate peer work constructively

**Session Structure**:
- **Minutes 0-10**: Presentation guidelines
- **Minutes 10-90**: Group presentations (3-4 groups)
  - 7 minutes presentation
  - 3 minutes Q&A
  - Random presenter selected
- **Minutes 90-105**: Break
- **Minutes 105-120**: Peer evaluation, course wrap-up

**Presentation Requirements**:

**Slide 1: Title & Team**
- Project title
- Team members
- Frameworks used

**Slide 2: Problem Statement**
- Research question
- Why it matters
- Dataset overview

**Slides 3-5: Methodology**
- Model architecture (include circuit diagram!)
- Code snippet showing key quantum component
- Training approach

**Slides 6-7: Results**
- Performance metrics (table or plot)
- Comparison to classical baseline
- Ablation study results

**Slide 8: Discussion**
- Key findings
- Quantum advantage analysis
- Challenges encountered

**Slide 9: Conclusion**
- Main takeaways
- Future work

**Presentation Tips**:
- Practice timing (7 minutes is strict!)
- Use visuals (plots, circuit diagrams)
- Avoid dense text slides
- Prepare for questions about design choices
- All team members should be ready to present

**Peer Evaluation Rubric** (submit after all presentations):
| Criterion | Weight | Rating (1-5) |
|-----------|--------|--------------|
| Technical implementation quality | 30% | |
| Innovation and creativity | 20% | |
| Results quality and analysis | 30% | |
| Presentation clarity | 20% | |

**Final Submission**: Report + code + slides due Saturday 23:59

---

## Assessment: Group Project (Assignment 3)

- **Handout**: Wednesday, Mar 11
- **Report due**: Saturday, Mar 14 at 23:59
- **Presentation**: Saturday, Mar 14 (during Session 15)
- **Group size**: 2-3 students
- **Framework**: Student choice (50/50 PennyLane/Qiskit)

### Grading Rubric (100 points total)

#### Written Report (60 points)
- **Problem formulation** (10 points)
  - Clear motivation and research question
  - Dataset appropriately described
  
- **Technical implementation** (25 points)
  - Correct use of quantum framework
  - Code quality and documentation
  - Reproducibility (can we run your code?)
  
- **Results and analysis** (15 points)
  - Appropriate metrics
  - Comparison to baseline
  - Ablation studies
  - Statistical rigor
  
- **Writing quality** (10 points)
  - Clear technical writing
  - Proper citations
  - LaTeX formatting

#### Oral Presentation (30 points)
- **Content** (15 points)
  - Technical accuracy
  - Completeness
  
- **Delivery** (10 points)
  - Clarity and timing
  - Handling of questions
  
- **Visuals** (5 points)
  - Effective use of slides
  - Circuit diagrams and plots

#### Peer Evaluation (10points)
- Based on peer feedback
- Team contribution assessment

### Suggested Project Timeline

**Tuesday (Session 11)**:
- Form groups
- Choose project topic
- Download dataset

**Wednesday (Session 12)**:
- Implement classical baseline
- Design quantum architecture
- Submit project proposal

**Thursday (Session 13)**:
- Implement quantum model
- Start training
- Debug issues

**Friday (Session 14)**:
- Complete training
- Run ablation studies
- Analyze results
- Write report

**Saturday AM (before Session 15)**:
- Finalize report
- Create presentation slides
- Practice presentation

**Saturday (Session 15)**:
- Present!
- Submit final report

---

## Software Requirements

All Week 1-2 packages plus:
```bash
# Optimization and active learning
pip install scikit-optimize botorch gpytorch
pip install ax-platform  # Facebook's adaptive experimentation

# Molecular generation
pip install rdkit ase pymatgen
pip install selfies  # SELF referencing Embedded Strings for molecules

# Statistical analysis
pip install pingouin statannot
pip install seaborn plotly  # Advanced visualization

# Report generation
pip install jupyterlab-latex
sudo apt-get install texlive-full  # For LaTeX reports
```

---

## Evening Tutorial Support

### Week 3 Tutorial Topics
- **Tuesday**: Project brainstorming, literature review strategies
- **Wednesday**: Data preprocessing, classical baselines
- **Thursday**: Debugging quantum circuits, training issues
- **Friday**: LaTeX report writing, presentation tips

### Office Hours
- **Tuesday-Friday**: 16:00-18:00 (open door for project help)
- **Saturday morning**: Last-minute support before presentations

---

## Textbook and Document References

### Primary References
1. **"Machine Learning in Quantum Sciences"** (Cambridge, 2025)
   - Chapter 9: QML Applications
   - Chapter 10: End-to-End Pipelines

2. **Key Papers by Topic**:
   - **Materials**: [Nature Mat. Inf. 1, 15 (2020)](https://www.nature.com/articles/s41524-020-00406-3)
   - **Active Learning**: [Comp. Mat. Sci. 129, 156 (2017)](https://doi.org/10.1016/j.commatsci.2016.12.004)
   - **QML Review**: [arXiv:2012.11922](https://arxiv.org/abs/2012.11922)

---

## Troubleshooting Guide

### Common Project Issues

**Problem**: Training not converging
- **Solution**: Reduce learning rate, increase epochs, check gradient magnitudes

**Problem**: Quantum circuit too deep
- **Solution**: Use hardware-efficient ansatz, reduce layers

**Problem**: No quantum advantage
- **Solution**: Try different encoding, increase problem size, analyze kernel expressivity

**Problem**: Code won't reproduce
- **Solution**: Fix random seeds, document environment, provide data

**Problem**: Running out of time
- **Solution**: Simplify model, use smaller dataset, focus on core results

---

## Success Criteria

A **successful** project:
- ✅ Runs without errors
- ✅ Has documented, readable code
- ✅ Compares to a reasonable classical baseline
- ✅ Includes ablation studies
- ✅ Has clear, honest discussion of results
- ✅ Is reproducible
- ✅ Presents findings clearly

An **exceptional** project:
- 🌟 Shows genuine quantum advantage
- 🌟 Novel application or approach
- 🌟 Thorough statistical analysis
- 🌟 Publication-quality figures
- 🌟 Could be extended to research paper

---

## Post-Course Resources

### For Further Learning
- [Qiskit Textbook - Advanced Topics](https://quantum.cloud.ibm.com/learning)
- [PennyLane QML Demos](https://pennylane.ai/qml/demos/) (100+ tutorials)
- [Xanadu Quantum Codebook](https://pennylane.ai/codebook) (Modules 7-9)

### Research Opportunities
- Continue project as independent study
- Submit to undergraduate research conferences (APS March Meeting)
- Extend to journal publication
- Apply for summer research internships (IBM, Google, Xanadu)

### Next Steps in QML
- Advanced quantum algorithms (quantum error correction, fault tolerance)
- Quantum hardware programming
- Quantum information theory
- Research seminars and reading groups

---

**Document Information**  
- **Created**: February 7, 2026  
- **Course**: QML-PHY-2026  
- **Week**: 3 Pedagogical Resources  
- **Framework**: 50% PennyLane, 50% Qiskit (Student Choice)  
- **Focus**: Group Project & Presentations  
- **Last Updated**: February 7, 2026
