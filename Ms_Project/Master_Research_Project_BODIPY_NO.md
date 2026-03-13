# Computational Design of Nitroreductase-Activated BODIPY Prodrugs for Hypoxia-Targeted Photodynamic Therapy

**A 9-10 Week Master's Research Project**

---

## 1. Introduction and objectives: Toward smart theranostic agents

This internship focuses on the *in silico* design of nitroreductase (NTR)-activated BODIPY prodrugs for hypoxia-targeted photodynamic therapy (PDT) in triple-negative breast cancer (TNBC). The goal is to design, model, and benchmark smart theranostic agents capable of selective activation in hypoxic tumor microenvironments.

### Project Scope (9-10 weeks, single molecule focus)

- **1 Reference Molecule**: Nitro-BODIPY from literature with experimental λ_max and fluorescence quantum yield (Φ_f)
- **1 Internal Prototype**: **BODIPY-NO** — a nitroreductase-cleavable prodrug design with enhanced hypoxia selectivity
- **Computational Methods**: TD-DFT (ωB97X-D/def2-SVP) for vertical excitations; ΔDFT for ΔE_ST estimation; ΔDFT+SOC for spin-orbit coupling trends

### Hardware Constraints (Updated Mar. 2026)
- **Available Resources**: 4 cores / 16 GB RAM
- **Methodology Adaptation**: Streamlined computational protocol optimized for limited resources

### Scientific Context

This project addresses a fundamental challenge in cancer therapy: **how to achieve tumor-selective activation** while minimizing off-target effects. We use TNBC as a paradigmatic case study due to its aggressive nature and lack of targeted therapy options.

#### Key Scientific Question

**How can we integrate a physical constraint (NIR absorption) and a biological vulnerability (hypoxia) into a single smart molecule?**

The success of this design rests on solving two interconnected challenges:

1. **Physical Constraint: Deep Tissue Penetration**
   - **Challenge**: Light penetration depth is limited; we must operate in the **NIR-I window (600-900 nm)** where tissue absorption is minimal
   - **Our Solution**: A **BODIPY core** engineered for NIR absorption through strategic substitutions at positions 3, 5, and *meso*

2. **Biological Vulnerability: Hypoxia-Selective Activation**
   - **Challenge**: Solid tumors are hypoxic (low oxygen), which limits classical PDT efficacy
   - **Our Solution**: A **nitroreductase (NTR)-cleavable prodrug** design where the nitro group is enzymatically reduced in hypoxic conditions, triggering fluorescence and phototoxicity *only* in the tumor

---

## 2. Theoretical Foundations and Methodology

### 2.1 General Methodological Architecture

For *in silico* molecular design, we use a streamlined cascade approach:

1. **Ground State Geometries**: DFT (B3LYP-D3/def2-SVP, 4 cores, %maxcore 3500)
2. **Vertical Excitation Energies**: TD-DFT/ωB97X-D/def2-SVP for λ_max (rapid screening)
3. **Singlet-Triplet Gaps**: ΔUKS for ΔE_ST (PDT efficiency indicator)
4. **Spin-Orbit Coupling**: ΔDFT+SOC (perturbative, ZORA) for ISC trends

**Note**: This protocol is optimized for 4-core machines; full OO-DFT/ΔSCF protocols are reserved for validation if time permits.

### 2.2 Why TD-DFT for This Project?

While TD-DFT has known limitations for BODIPY systems (mild open-shell character), it remains suitable for:

- **Rapid screening** of λ_max trends (accuracy ~0.2-0.3 eV, sufficient for design decisions)
- **Relative comparisons** between reference and prototype
- **Resource-constrained environments** (4 cores, 16 GB RAM)

**Validation Strategy**: Benchmark against experimental λ_max for the reference molecule; if MAE > 0.2 eV, discuss limitations in the report.

### 2.3 Practical Recommendations for 4-Core Machines

- **RIJCOSX**: Always use for hybrid functionals (1.5-2× speedup)
- **def2-SVP**: Preferred over def2-TZVP for resource constraints (acceptable accuracy for screening)
- **Batch Processing**: Run calculations overnight for ADC(2) validation
- **Parallelization**: Run multiple molecules in parallel rather than increasing cores per job

---

## 3. Detailed Protocol: ORCA 6.1 Calculations

### Phase 1: Ground State (S₀) Geometry Optimization

#### Objective
Find the lowest-energy 3D structure of the molecule in the singlet ground state.

#### ORCA 6.1 Input: S₀ Optimization in Gas Phase

```orca
! Opt RKS B3LYP D3BJ def2-SVP TightSCF RIJCOSX
%pal
  nprocs 4
end
%scf
  MaxIter 500
  ConvForce 1e-6
end
%geom
  MaxStep 0.2
  Trust 0.3
end
* xyz 0 1
[COORDINATES]
*
```

**Output Files**: `S0_gas_opt.gbw`, `S0_gas_opt.xyz`

**Estimated Time**: 45-90 min (4 cores)

#### ORCA 6.1 Input: S₀ Optimization in Biological Environment (SMD)

```orca
! Opt RKS B3LYP D3BJ def2-SVP TightSCF RIJCOSX
! CPCM
! SMD

%pal
  nprocs 4
end

%cpcm
  SMDSolvent "mixed"
end

%scf
  MaxIter 500
  ConvForce 1e-6
end

%geom
  MaxStep 0.2
  Trust 0.3
end

* xyz 0 1
[COORDINATES from S0_gas_opt.xyz]
*
```

**Output Files**: `S0_water_opt.gbw`, `S0_water_opt.xyz`

**Estimated Time**: 60-120 min (4 cores)

**Validation**: Check for no imaginary frequencies (Frequency-Only calculation if doubts).

---

### Phase 2: Vertical Excitations (Absorption, λ_max)

#### Objective
Calculate the absorption energy (S₀ → S₁) on frozen S₀ geometry to obtain λ_max.

#### ORCA 6.1 Input: TD-DFT for Vertical Excitation

```orca
! TDDFT wB97X-D def2-SVP AutoAux RIJCOSX
! CPCM
! SMD

%pal
  nprocs 4
end

%cpcm
  SMDSolvent "mixed"
end

%tddft
  n_roots 10
  DoNTOs true
end

* xyzfile 0 1 S0_water_opt.xyz
```

**Key Output**: S₁ energy in `.out` file

**Wavelength Conversion**:
$$\lambda_{\text{max}} (\text{nm}) = \frac{1240 \text{ eV·nm}}{E_{\text{S}_1} (\text{eV})}$$

**Output File**: `TDDFT_vertical.out`

**Estimated Time**: 90-150 min (4 cores)

#### Analysis
- **Clinical Target**: λ_max in NIR-I window (600-900 nm), ideally 700-800 nm
- **Benchmarking**: Compare with experimental data for reference molecule

---

### Phase 3: Triplet State Optimization (ΔE_ST for PDT Potential)

#### Objective
Optimize the triplet T₁ geometry to estimate singlet-triplet gap (ΔE_ST), crucial for ISC efficiency.

#### ORCA 6.1 Input: T₁ Optimization in Solution

```orca
! Opt UKS B3LYP D3BJ def2-SVP TightSCF RIJCOSX
! CPCM
! SMD

%pal
  nprocs 4
end

%cpcm
  SMDSolvent "mixed"
end

%scf
  HFTyp UKS
  SCF_ALGORITHM DIIS_TRAH
  MaxIter 500
  ConvForce 1e-6
end

%geom
  MaxStep 0.2
  Trust 0.3
end

* xyz 0 3
[COORDINATES from S0_water_opt.xyz]
*
```

**Note**: Multiplicity is 3 (triplet), hence `0 3`.

**Output Files**: `T1_water_opt.gbw`, `T1_water_opt.xyz`

**Estimated Time**: 90-150 min (4 cores)

#### Singlet-Triplet Gap Calculation

$$\Delta E_{\text{ST}} = E_{\text{S}_1}(\text{geom S}_0) - E_{\text{T}_1}(\text{geom T}_1)$$

**Interpretation**:
- **Small ΔE_ST** (< 0.1 eV) → Efficient ISC (excellent for PDT)
- **Large ΔE_ST** (> 0.2 eV) → Slow ISC (problematic for PDT)

---

### Phase 4: Spin-Orbit Coupling (SOC) and PDT Potential

#### Objective
Calculate SOC constants to estimate ISC rates.

#### ORCA 6.1 Input: ΔDFT+SOC (Perturbative)

```orca
! UKS PBE0 D3BJ def2-SVP ZORA RIJCOSX AutoAux TightSCF
! CPCM
! SMD

%pal
  nprocs 4
end

%cpcm
  SMDSolvent "mixed"
end

%scf
  HFTyp UKS
  SCF_ALGORITHM DIIS_TRAH
  MaxIter 500
  ConvForce 1e-6
end

%tddft
  dosoc true
end

* xyzfile 0 1 S0_water_opt.xyz
```

**Key Output**: "Spin-Orbit Coupling elements" section; identify S₁↔T₁ couplings

**Typical Values**: 1-10 cm⁻¹ (no heavy atom), 50-200 cm⁻¹ (with iodine/bromine)

**Output File**: `DeltaDFT_SOC.out`

**Estimated Time**: 45-90 min (4 cores)

---

### Phase 5: Nitroreductase Activation Mechanism (MEP Analysis)

#### Objective
Verify that the nitro group is properly positioned for enzymatic cleavage and that the activation mechanism is feasible.

#### Workflow with Multiwfn

1. **Calculate Atomic Charges** from S₀ optimized geometry:

```bash
# In Multiwfn (interactive commands)
# 1. Load wfn/mkl file from S0_water_opt.out
# 2. Select "Charge analysis"
# 3. Choose method (Hirshfeld recommended)
```

2. **Visualize Electrostatic Potential (MEP)**:

```bash
# Generate ESP grid
multiwfn S0_water_opt.out
# Option: "5. Generate cube file for ESP"
```

**Analysis Criteria**:
- **Nitro group accessibility**: Nitro group must be exposed (not sterically hindered)
- **Charge distribution**: Nitro group should have partial negative charge (electrophilic)
- **Activation energy estimate**: Compare HOMO-LUMO gap before/after nitro reduction

---

## 4. Time Estimates and Project Planning

### 4.1 Detailed Time Table per Step

| Phase | Method & Theory | Property | Complexity | Time (4 cores) | Remarks |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Phase 1a: S₀ opt. (gas)** | B3LYP-D3/def2-SVP | S₀ geometry | DFT (Economic) | 45-90 min | Quick reconnaissance |
| **Phase 1b: S₀ opt. (solution)** | B3LYP-D3/def2-SVP + SMD | S₀ in biological environment | DFT (Economic) | 60-120 min | Starting point for all calculations |
| **Phase 2: Vertical excitation** | TD-DFT/ωB97X-D/def2-SVP | λ_max (absorption) | TD-DFT (Moderate) | 90-150 min | Standardized for rapid screening |
| **Phase 3: T₁ optimization** | ΔUKS B3LYP/def2-SVP + SMD | T₁ geometry, ΔE_ST | ΔDFT (Moderate) | 90-150 min | Robust, good success rate |
| **Phase 4: SOC** | ΔDFT+SOC (PBE0, ZORA) | SOC constants | ΔDFT (Economic) | 45-90 min | Sufficient for trends |
| **Phase 5: Post-processing** | Multiwfn (ESP, charges) | MEP, atomic charges | Post-SCF (Fast) | 5-15 min | Local analysis, very fast |

### 4.2 Total Time per Molecule

**Total per molecule (4 cores)**:
- **Complete protocol**: ~5.5-10 hours wall time
- **With buffer (+50%)**: ~8-15 hours wall time (accounting for convergence issues)

### 4.3 Project Timeline (9-10 Weeks)

| Week | Tasks | Deliverables |
| :--- | :--- | :--- |
| **Week 1** | Literature review + reference molecule selection | Bibliography summary (1-2 pages) |
| **Week 2** | Build molecular structures (reference + prototype) | 2 validated .xyz files |
| **Week 3** | S₀ optimizations (gas + solution) | S₀_opt.gbw and .xyz for both molecules |
| **Week 4** | Vertical excitations (TD-DFT) | λ_max values, absorption spectra |
| **Week 5** | T₁ optimizations + ΔE_ST calculation | T₁_opt files, ΔE_ST table |
| **Week 6** | SOC calculations | SOC constants, ISC efficiency analysis |
| **Week 7** | MEP analysis + nitro activation mechanism | Charge analysis, ESP maps |
| **Week 8** | Benchmarking + Go/No-Go decision | Comparison table, scoring |
| **Week 9** | Report writing | Draft report (20-30 pages) |
| **Week 10** | Final report + presentation | Final report + 15-slide presentation |

**Buffer Strategy**:
- Weeks 5-6: +50% buffer for T₁ convergence issues
- Week 8: Fallback to TD-DFT-only analysis if SOC fails

---

## 5. Convergence Strategies for Difficult Cases

### Checklist for T₁ Convergence Issues

1. **Increase SCF Damping**:
   ```orca
   %scf
     DampPercentage 60
     LevelShift 0.5
   end
   ```

2. **Use Robust Algorithm**:
   ```orca
   %scf
     SCF_ALGORITHM DIIS_TRAH
     TRAH_MaxDim 20
   end
   ```

3. **Reduce Geometry Step**:
   ```orca
   %geom
     MaxStep 0.1
     Trust 0.15
   end
   ```

4. **Try Larger Basis (if RAM permits)**:
   ```orca
   ! Opt UKS B3LYP D3BJ def2-TZVP TightSCF
   ```

### Plan B (If T₁ Fails After 3 Attempts)

- Use TD-DFT vertical excitations only (S₀ → S₁, S₀ → T₁)
- Estimate ΔE_ST from vertical gaps (less accurate, but acceptable for screening)
- Document limitations in report

---

## 6. Context and Challenges

### Challenge 1: Tumor Hypoxia

Most solid tumors are hypoxic, limiting classical PDT (Type II, oxygen-dependent).

**Our Strategy**:
- **NTR-activated prodrug**: Selective activation in hypoxic regions
- **PDT Type I potential**: Design for radical generation (less oxygen-dependent)

**Analysis Question**: Does our BODIPY-NO design support Type I PDT? (Check ΔE_ST and SOC)

### Challenge 2: Selectivity and Controlled Activation

**Strategy**:
- **Nitroreductase overexpression**: Hypoxic tumors overexpress NTR
- **Enzymatic cleavage**: Nitro group reduction triggers fluorescence and phototoxicity

**Computational Validation**:
- Verify nitro group accessibility (MEP analysis)
- Estimate activation barrier (HOMO-LUMO gap change upon reduction)

### Challenge 3: Deep Tissue Penetration

**Target**: NIR-I (600-900 nm), ideally 700-800 nm

**Design Modifications**:
- Electron-donating groups at positions 3, 5
- Extended π-conjugation at *meso* position

**Analysis**: Does nitro group modification affect λ_max? (Compare reference vs. prototype)

---

## 7. Go/No-Go Decision Grid

### Reference Molecule (Nitro-BODIPY from Literature)

| Criterion | Target | Weight |
| :--- | :--- | :--- |
| λ_max (experimental) | 500-600 nm | 30% |
| Φ_f (experimental) | > 0.1 | 20% |
| ΔE_ST (calculated) | < 0.15 eV | 25% |
| SOC (calculated) | > 10 cm⁻¹ | 15% |
| Nitro accessibility | Exposed (MEP) | 10% |

### Prototype: BODIPY-NO (NTR-Activated Prodrug)

| Criterion | Target | Weight |
| :--- | :--- | :--- |
| λ_max (calculated) | 650-750 nm (NIR-I) | 30% |
| ΔE_ST (calculated) | < 0.10 eV (enhanced ISC) | 25% |
| SOC (calculated) | > 30 cm⁻¹ (heavy atom effect) | 20% |
| Nitro accessibility | Exposed, partial negative charge | 15% |
| Activation feasibility | HOMO-LUMO gap reduction > 0.5 eV | 10% |

**Decision Rule**:
- **Score ≥ 70%**: Go (promising candidate)
- **Score < 70%**: No-Go (discuss limitations, propose improvements)

---

## 8. Benchmarking Strategy

### 8.1 Reference Molecule Selection

**Criteria** (descending priority):
1. **λ_max experimental**: 500-600 nm (well-characterized, visible range)
2. **Φ_f experimental**: > 0.1 (robust fluorescence)
3. **NTR activation data**: If available (rare but ideal)
4. **Accessibility**: Recent article (< 5 years), complete data

**Recommended Sources**:
- *Journal of Medicinal Chemistry* (NTR-activated prodrugs)
- *Chemical Science* (hypoxia-targeted therapy)
- *Angewandte Chemie* (BODIPY design)

### 8.2 Benchmarking Procedure

1. **Select 1 Nitro-BODIPY** from literature with experimental λ_max, Φ_f
2. **Reproduce with Same Protocol**:
   - Optimize geometry (B3LYP-D3/def2-SVP, SMD)
   - Calculate λ_max (TD-DFT/ωB97X-D/def2-SVP)
   - Compare with experimental values
3. **Evaluate Error**:
   - MAE < 0.2 eV (≈ 20 nm at 700 nm) → **Method validated**
   - MAE > 0.2 eV → Discuss limitations (basis set, solvent, functional)
4. **Apply to Prototype** with confidence

### 8.3 Example Benchmarking Table

| Molecule | λ_max exp. (nm) | λ_max calc. (nm) | Error (nm) | Φ_f exp. | Remarks |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Nitro-BODIPY (ref.) | 550 | 565 | +15 | 0.15 | Good agreement ✓ |
| BODIPY-NO (prototype) | — | 680-720 | — | — | NIR-I redshift expected |

---

## 9. Final Deliverables

1. **Bibliography Summary** (1-2 pages): State-of-the-art on NTR-activated BODIPY and hypoxia-targeted PDT
2. **Calculation Files**: All `.gbw`, `.out`, `.xyz` archived with clear naming convention
3. **Results Tables**: λ_max, ΔE_ST, SOC, atomic charges for both molecules
4. **Figures**: Absorption spectra, MEP maps, optimized structures
5. **Internship Report**: 20-30 pages
   - Sections: Introduction, Theory/Methods, Results, Discussion, Conclusion
   - Results: Benchmarking (reference), prototype properties, Go/No-Go scoring
   - Discussion: Link computational results to clinical challenges (hypoxia, selectivity)
6. **Oral Presentation**: 15 slides + 10 min presentation

---

## 10. Skills Acquired

- **Applied Quantum Chemistry**: DFT, TD-DFT, ΔDFT, perturbative SOC calculations
- **Theoretical Analysis**: Understand λ_max, adiabatic energies, ΔE_ST, SOC constants
- **High-Performance Computing**: ORCA 6.1 on Linux, resource management (4 cores, 16 GB RAM)
- **Data Analysis**: Multiwfn post-processing, comparative plots
- **Scientific Communication**: Technical report writing, structured oral presentation
- **Critical Thinking**: Link computational design to real clinical challenges

---

## 11. Essential Resources and References

### Computational Resources
- **HPC Server**: Linux + SLURM (or equivalent)
- **Software**: ORCA 6.1, Multiwfn, Avogadro, VMD (visualization)

### Key References
- ORCA 6.1 Manual (sections: DFT, TDDFT, ΔDFT, ZORA)
- Literature: NTR-activated prodrugs, hypoxia-targeted PDT, BODIPY design
- Benchmarking: Find 1-2 articles with experimental data for nitro-BODIPY

---

## 12. Scientific Impact and Valorization

### Publication Potential

This project can lead to:

- **Methodological Note**: "TD-DFT benchmarking for NTR-activated BODIPY prodrugs" (J. Comput. Chem. or Chem. Phys. Lett.)
- **Design Article**: "In silico design of hypoxia-selective BODIPY for TNBC PDT" (J. Photochem. Photobiol. B or Eur. J. Pharm. Sci.)

### Career Opportunities for the Student

- **PhD Position**: Computational medicinal chemistry, drug design
- **Industry Role**: Sanofi, Servier (molecular modeling)
- **Rare Expertise**: NTR-activated prodrug design is a niche skill

---

**Document prepared for AIMS Master 2 Research Internship – 2026**

---

## 13. Student Recommendations: Maximizing Success

### General Strategy

1. **Week 1: Literature Deep Dive**
   - Focus on **NTR-activated prodrugs** (not just BODIPY)
   - Identify **1 reference molecule** with complete experimental data
   - Discuss selection with supervisor early

2. **Week 2: Molecular Building**
   - Use Avogadro/IQmol for initial structures
   - Pre-optimize with GFN2-xTB (fast, good starting point)
   - Validate geometries visually (no steric clashes)

3. **Week 3-4: Rapid Execution**
   - Run S₀ optimizations in parallel (reference + prototype)
   - Launch TD-DFT immediately after S₀ convergence
   - Archive all files with clear naming (`S0_ref_opt.gbw`, `S0_proto_opt.gbw`)

4. **Week 5-6: Convergence Management**
   - If T₁ fails, escalate checklist (Section 5)
   - After 3 failed attempts, activate Plan B (TD-DFT vertical only)
   - **Do not waste time** on hopeless cases

5. **Week 7-8: Analysis and Decision**
   - Apply Go/No-Go grid objectively
   - If score < 70%, discuss **why** (design flaw? method limitation?)
   - Propose improvements (even if not implemented)

6. **Week 9-10: Writing and Presentation**
   - Start report early (Week 8 draft)
   - Focus on **scientific narrative**: problem → design → validation → decision
   - Practice presentation timing (10 min strict)

### Risk Management

| Risk | Symptom | Action |
| :--- | :--- | :--- |
| **T₁ convergence failure** | Energy oscillates, geometry distorts | Escalate checklist → Plan B after 3 attempts |
| **TD-DFT MAE > 0.2 eV** | Poor benchmarking | Discuss functional/basis limitations in report |
| **HPC queue saturation** | Wait time > 24h | Run overnight batches, reduce nprocs if needed |
| **Reference molecule unavailable** | No experimental data | Use closest analog from literature, justify |
| **Time overrun (9 weeks)** | Cumulative delay | Focus on prototype only, skip reference validation |

### File Naming Convention

```
S0_ref_gas_opt.gbw       # Reference, gas phase, S0 optimization
S0_ref_water_opt.gbw     # Reference, solution, S0 optimization
TDDFT_ref_vertical.out   # Reference, TD-DFT vertical excitation
T1_proto_opt.gbw         # Prototype, T1 optimization
SOC_proto_out.gbw        # Prototype, SOC calculation
```

---

**Last Updated: March 11, 2026 (Adapted for AIMS Master Program, 9-10 weeks, 4 cores/16 GB RAM, BODIPY-NO prototype)**
