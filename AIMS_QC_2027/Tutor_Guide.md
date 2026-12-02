# Tutor Guide — Course 4: Quantum Computing and Programming (AIMS-Cameroon, 2027)

> **Audience:** tutors and associated tutor · **Version:** 2027.1 · **Last updated:** 2026-12-02
> **Source of truth:** [`FACTS.md`](FACTS.md) for dates, deadlines, weights and hardware.
> **Instructor-only:** do not distribute this file to students.

**Tutors:** Giresse (`alain.tene@aims-cameroon.org`) & Abraham Ponra (`abraham.ponra@aims-cameroon.org`)  
**Associated tutor:** Sao Temgoua Myke-Vital (PhD student, University of Yaoundé I)  
**Cohort:** 8 students in Classroom 3 (SF) — **4 pairs**, 2 AIMS tutors + 1 associated tutor  
**Schedule:** 11:00–13:00, **Monday 4 to Friday 22 January 2027** (Saturday 23 January is a departure/feedback buffer, no class)

---

## 1. Your role in the 2-hour PRIMM studio

Everything happens in the **11:00–13:00** block, following the **PRIMM** cycle (*Predict–Run–Investigate–Modify–Make*):

1. **11:00–11:10 (Warm-up):** launch the **3–4 MCQs** from `assessments/Daily_Quizzes_Bank.md` while you spot the blockers from the previous day's homework.
2. **11:10–12:00 (Concept *Predict* + *Run/Investigate* live coding):** enforce the **Predict** pause before running a cell — each pair writes down or votes on the expected output. Remind them that `qml.snapshots` is a simulator lens, unavailable on real hardware.
3. **12:00–12:50 (Guided studio *Modify/Make*):** actively circulate among your **4 students (2 pairs)**. Use the Quantum Parsons Problems to catch ordering errors early. **Never type the code for them** — ask questions: *"Which device are you using?"*, *"How many wires does your observable act on?"*, *"What is the shape of `params`?"*.
4. **12:50–13:00 (Wrap-up):** check that all 8 students know how to open the evening's homework before leaving Classroom 3.

---

## 2. The 5 QIS misconceptions: PRIMM, Parsons and visuals

Drawing on QIS education research (QCCS/QISCIT & VIS4QC), watch for these five traps and use `utils/quantum_viz.py` (Phase Disks, 2D Grover geometry, density-matrix heatmaps) and `utils/bloch_viz.py`:

| # | Misconception | Clue | Remediation |
|---|---|---|---|
| 1 | **Superposition = hidden coin**: $|+\rangle$ would secretly be $|0\rangle$ or $|1\rangle$ before measurement | W1D1–D2 | Compare $H|0\rangle$ then $H$ (deterministic return to $|0\rangle$ through phase interference) with a 50/50 draw; inspect the amplitudes with `qml.snapshots` and `plot_phase_disks` |
| 2 | **Speedup = classical parallelism**: Deutsch/Grover would evaluate all inputs at once | W1D4, W2D1 | Walk through the Deutsch Parsons problem and `plot_grover_geometry()` to show that **interference** cancels the wrong paths |
| 3 | **Entanglement = faster-than-light signal**: measuring Alice would send an instantaneous message to Bob | W1D5, HW1 | Show that Bob's local marginal stays 50/50 until the 2 classical bits $(m_0,m_1)$ arrive |
| 4 | **Superposition = statistical noise**: confusion between pure surface / mixed interior | W3D1–D2 | Compute the purity $\mathrm{Tr}(\rho^2)$ with `qml.density_matrix`, plot `plot_density_matrix_comparison` and the shrinking of the Bloch vector |
| 5 | **Bloch/entanglement illusion**: $|B_{00}\rangle$ would be two pure arrows on two spheres | W1D2 | `qml.density_matrix(wires=0)` on $|B_{00}\rangle$ gives $\rho_0 = \frac{1}{2}I$, hence $\vec{r}=(0,0,0)$ at the **centre** of the Bloch ball |

### Misconception → QIS probe → quiz item mapping

| Misconception | Probe | Quiz item | Day |
|---|---|---|---|
| 1. Hidden coin | **P1** | W1D2 Q1 | W1D1–D2 |
| 2. Classical parallelism | **P2** | W1D4 Q1 / W2D1 Q2 | W1D4, W2D1 |
| 3. FTL signal | **P3** | W1D5 Q2 | W1D5, HW1 |
| 4. Statistical noise | **P4** | W3D1–D2 Q2 | W3D1–D2 |
| 5. Bloch illusion | **P4** (sub-item) | W1D3 Q4 | W1D2 |

The probes P1–P4 stay at four so as not to break `assessments/analyze_learning_gains.py`; misconception 5 is assessed as a sub-item of P4.

---

## 3. AI guardrails, fading and 5-min orals

* **Worked-Example Fading:** W1 provides structured `# TODO` cells + Parsons; W2 moves to function signatures + debug clinic (`W2D5`); W3 moves to autonomous code and mini-projects.
* **Socratic AI guardrails:** LLMs may explain an error message, **never** generate a copy-pasted solution without understanding. Every AI-assisted fix must contain a student-written `# Why: ...` comment explaining the quantum or PennyLane reason.
* **5-min orals (days 5 and 10):** use `assessments/Oral_Walkthrough_Rubric.md`. Organisation **in parallel**: Giresse takes pairs 1–2 (4 students), Abraham pairs 3–4 (4 students), i.e. **20 min per tutor**; Myke-Vital does spot checks. Draw **2 questions** from the 15 in the rubric, per student.

---

## 4. Unified Bell-state convention (`|B_{xy}⟩`)

Always reinforce the single notation used in the lectures, labs and homework:

$$|B_{xy}\rangle = \frac{1}{\sqrt{2}}\big(|0y\rangle + (-1)^x |1(1-y)\rangle\big), \quad x,y \in \{0,1\}$$

Preparation rule: `PauliX(0)` if $x=1$, `PauliX(1)` if $y=1$, then `Hadamard(0)` and `CNOT(wires=[0, 1])`. The "uncompute" `CNOT(0, 1)` then `Hadamard(0)` maps $|B_{xy}\rangle \to |xy\rangle$, which directly explains why Alice sends $(m_0, m_1)=(x, y)$ in teleportation.

---

## 5. The 6 PennyLane pitfalls to watch

1. **Wrong NumPy import:** `import numpy as np` instead of `from pennylane import numpy as np` with `qml.grad` → zero gradient or `TypeError` on `requires_grad=True`.
2. **Shots and analytic expectation:** with PennyLane **0.45.1**, use `@qml.set_shots(1000)` above `@qml.qnode(dev)` for `qml.counts` / `qml.sample`, and omit it for exact `qml.probs` or `qml.grad` in VQE.
3. **Wire indices:** `qml.CNOT(wires=[0, 1])` vs `wires=(0, 1)` vs forgetting `wires=[0, 1]` in `qml.probs(wires=[0, 1])`.
4. **Non-differentiable parameters:** forgetting `requires_grad=True` in `params = np.array([...], requires_grad=True)` in the week-2 VQE.
5. **Noise on `default.qubit`:** `qml.DepolarizingChannel` or `qml.BitFlip` on `default.qubit` fails or ignores the channels — switch to `qml.device("default.mixed", wires=...)` in week 3.
6. **Observable syntax:** `qml.Z(0) @ qml.Z(1)` and `qml.PauliZ(0) @ qml.PauliZ(1)` work; linear combinations are written `0.5 * qml.Z(0) + 0.3 * (qml.X(0) @ qml.X(1))`.

---

## 6. Homework, grading and mini-project logistics

* **Homework collection and self-grading:** students submit their `.ipynb` (passing `assert` cells + answered markdown questions) **before 10:30 on the day given in [`FACTS.md`](FACTS.md)** — there is **no** Saturday deadline. Run `python3 assessments/grade_submissions.py <folder> --output grades.csv` for a pass/fail CSV over the 8 students, then flag **one** common error at the 11:00 warm-up.
* **Cheat sheet and slides:** hand out `slides/CheatSheet_PennyLane_2027.pdf` (A4 double-sided, 2 pages) on day 1 and project `slides/Warmup_Quizzes_Slides.pdf`, `slides/Week{1,2,3}_Slides.pdf` and `slides/QFT_QPE_Shor_TakeHome_Slide.pdf`. For visual remediation in week 1, see `setup/Offline_Interactive_Tools.md` (Quirk & QuVis).
* **Runsheet and `pytest` invariants:** follow `Instructor_Runsheet_15Days.md` for coordination among the 4 people and run `pytest -v tests/` in weeks 2–3 to show the physical-invariant tests.
* **Solutions and clean ZIP:** the verified answers are in `solutions/Solutions_Reference.md`; the projectable notebooks are in `solutions/notebooks/*_SOLVED.ipynb`. Build the student/instructor archives with `bash setup/make_release.sh` (or `make release`).
* **QIS pre/post tracking:** record the day-0 (`setup/Day0_Diagnostic.ipynb`) and day-15 (`assessments/Final_Practical_Quiz.ipynb`) scores in `assessments/qis_prepost_template.csv` and `assessments/QIS_PrePost_Tracking_Sheet.md`, then compute the normalised Hake gain with `python3 assessments/analyze_learning_gains.py`.
* **Week-3 mini-projects:** topic choice is made on **Friday 15 January before 13:00** via an asynchronous form (`W2D5`). Each pair starts from its notebook in `projects/Starter_Topic{A,B,C}_*.ipynb` or `projects/Starter_QAOA_Africa_Microgrid_Routing.ipynb`, uses `projects/Peer_Review_Form.md` on Friday 22 January, and receives `projects/Next_Steps_Master_Essay_RB4.md` for the Master's essay / RB4. Help pairs **narrow** the scope: 2–3 qubits of working code + 1 clear figure + 3 slides beats an unfinished 6-qubit ambition.
* **Absence from an oral:** justified absence → retake within 48 h with another tutor; unjustified absence → 0 for the oral component.
