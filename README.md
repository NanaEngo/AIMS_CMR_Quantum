# Quantum Machine Learning in the Physical Sciences (AIMS 2026)

**African Institute for Mathematical Sciences (AIMS), Cameroon**  
**Academic Year**: 2025-2026  
**Course Code**: QML-PHY-2025  

![AIMS Logo](https://upload.wikimedia.org/wikipedia/commons/thumb/6/62/AIMS_Network_Logo.jpg/320px-AIMS_Network_Logo.jpg)

## 📌 Course Overview

This repository contains the official teaching materials, practical labs, and resources for the **Quantum Machine Learning (QML)** module of the AIMS Quantum Sciences Master's programme. 

This 30-hour intensive course (3 credits) bridges the gap between quantum mechanics and machine learning, equipping students with the skills to solve complex problems in physics and materials science using state-of-the-art hybrid quantum-classical algorithms.

**Key Themes:**
- **"PennyLane-First" Approach**: Leveraging differentiable quantum programming.
- **Strategic Qiskit Integration**: For quantum chemistry and hardware access.
- **Active Learning**: Hands-on coding in every session.
- **Project-Based**: Culminating in a self-directed research project.

---

## 📅 Curriculum Structure

The course is divided into three intensive weeks (Feb 24 - Mar 14, 2026):

### [Week 1: Quantum Framework Foundation](./Week1/)
*"Learning to walk before running"*
- **Lab 11**: Qiskit Setup & First Circuits
- **Lab 12**: Simulators, Noise Models & Error Mitigation
- **Lab 13**: PennyLane Basics & Differentiable Programming
- **Lab 14**: Hybrid Quantum-Classical Models (Torch/TF integration)
- **Lab 15**: Framework Comparison (VQE Case Study)

### [Week 2: ML Applications in Physics](./Week2/)
*"From theory to applications"*
- **Lab 21**: Quantum Data Encoding Strategies (Angle, Amplitude, Basis)
- **Lab 22**: Quantum Neural Networks (QNN) & Ansatz Design
- **Lab 23**: Quantum Gradients, Barren Plateaus & QNG
- **Lab 24**: Quantum Kernels for Molecular Classification
- **Lab 25**: Critical Reflection & Project Planning

### [Week 3: Advanced Topics & Capstone](./Week3/)
*"Integration and execution"*
- **Lab 31**: Materials Discovery Pipeline (Active Learning)
- **Lab 32-34**: Capstone Project (Design, Implementation, Evaluation)
- **Lab 35**: Group Presentations & Oral Defense

---

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.10+
- Jupyter Notebook / Lab

### Quick Start
1. **Clone the repository**:
   ```bash
   git clone https://github.com/NanaEngo/AIMS_QML_2026.git
   cd AIMS_QML_2026
   ```

2. **Install dependencies**:
   ```bash
   # For Students (Standard Environment)
   pip install -r Week0/requirements.txt
   
   # For Instructors (Grading Tools)
   pip install -r requirements-instructor.txt
   ```

3. **Verify Installation**:
   Open `Week1/Lab11_Qiskit_Fundamentals.ipynb` and run the first cell.

---

## 🎓 Automated Assessment (nbgrader)

This course uses **nbgrader** for automated assignment collection and grading.

**For Students:**
- **Do NOT rename** notebooks or delete metadata cells.
- Write your solutions *only* between the `### BEGIN SOLUTION` markers or in designated cells.
- Submit your completed notebooks via the AIMS Learning Management System (LMS).

**For Tutors:**
- See [NBGRADER_Quick_Reference.md](./NBGRADER_Quick_Reference.md) for generation and grading workflows.
- Assignments are defined in `nbgrader_config.py`.

---

## 📚 Resources

- **Textbook**: *Machine Learning in Quantum Sciences* (Cambridge University Press, 2025)
- **Reading**: [Modern Applications of Machine Learning in Quantum Sciences](https://arxiv.org/abs/2204.04198) (arXiv:2204.04198)
- **Documentation**:
  - [PennyLane Documentation](https://docs.pennylane.ai/)
  - [Qiskit Documentation](https://docs.quantum.ibm.com/)

---

## 👥 Course Team

**Instructors**:
- **Prof. S. G. Nana Engo** (University of Yaounde I)
- **Abraham PONRA** (AIMS Cameroon)
- **Anicet Kammogne** (AIMS Cameroon)

**Administration**:
- **Daniel Duviol Tcheutia** (Academic Director, AIMS Cameroon)

---

&copy; 2026 AIMS Cameroon. All rights reserved.
