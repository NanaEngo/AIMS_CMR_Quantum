# FACTS.md — Canonical reference sheet · Course 4 (2027)

> **Audience:** students, tutors, instructor
> **Version:** 2027.2
> **Last updated:** 2026-12-03
> **Owner:** Prof. Serge Guy Nana Engo
> **Role:** single source of truth for dates, deadlines, weights, schedules, hardware and contacts.
> In case of contradiction with another document, **this sheet prevails**: fix the other document, not this one.

---

## 1. Course identity

| Item | Value |
|---|---|
| Course | Course 4 — *Quantum Computing and Programming* (V2027) |
| Institution | AIMS-Cameroon (Limbe), Quantum Stream |
| Block | Review Block 3 |
| Teaching period | **Monday 4 – Friday 22 January 2027** (15 working days) |
| Departure / feedback buffer | **Saturday 23 January 2027** — no teaching |
| Daily schedule | **11:00–13:00** (2 h/day) |
| Room | Classroom 3, 2nd floor SF |
| Cohort | **8 students = 4 pairs** |
| Language | All documentation, student materials, and instructions in **English** |

**Structural constraint:** the 08:40–10:40 slot is taken by *Materials Science & Crystallography* (A. Schleife). There is therefore **only one 2-hour block per day**. Any proposal that assumes afternoon sessions is out of scope.

---

## 2. Team

| Role | Name | Contact |
|---|---|---|
| Lead instructor | Prof. Serge Guy Nana Engo (Univ. of Yaoundé I) | `serge.nana-engo@facsciences-uy1.cm` |
| AIMS tutor | Giresse | `alain.tene@aims-cameroon.org` |
| AIMS tutor | Abraham Ponra | `abraham.ponra@aims-cameroon.org` |
| Associated tutor | Sao Temgoua Myke-Vital (PhD student, UY1) | via AIMS / UY1 |
| AIMS IT | Dr Daniel Duviol Tcheutia / IT team | via `setup/Email_Template_IT_AIMS.md` |

---

## 3. 15-day calendar

| Day | Date | Week | Studio | Homework |
|---|---|---|---|---|
| 0 | before 4 Jan | — | Environment diagnostic + QIS pre-test | — |
| 1 | Mon 4 Jan | W1 | Qubits, gates, Bloch, `QNode` | — |
| 2 | Tue 5 Jan | W1 | Bell basis, Phase Disks, `ρ0`, `qml.snapshots` | **HW1 released** |
| 3 | Wed 6 Jan | W1 | Measurement = sampling, shot noise | — |
| 4 | Thu 7 Jan | W1 | Deutsch interference, oracles | **HW1 due; HW2 released** |
| 5 | Fri 8 Jan | W1 | Teleportation + orals | — |
| 6 | Mon 11 Jan | W2 | 2-qubit Grover | **HW2 due; HW3 released** |
| 7 | Tue 12 Jan | W2 | VQE on a 2-qubit Hamiltonian | **HW4 released** |
| 8 | Wed 13 Jan | W2 | VQE: ansatz depth | **HW3 due** |
| 9 | Thu 14 Jan | W2 | VQE: optimisation and landscapes | — |
| 10 | Fri 15 Jan | W2 | Debug clinic + topic choice + orals | **HW4 due; topic choice** |
| 11 | Mon 18 Jan | W3 | `default.mixed`, purity, ZNE | **HW5 released** |
| 12 | Tue 19 Jan | W3 | 3-qubit repetition code | — |
| 13 | Wed 20 Jan | W3 | Supervised mini-project | **HW5 due** |
| 14 | Thu 21 Jan | W3 | Supervised mini-project | — |
| 15 | Fri 22 Jan | W3 | Final quiz 45 min + presentations + peer review | — |
| — | Sat 23 Jan | — | Departure / feedback, **no class** | — |

---

## 4. Homework deadlines

All homework is submitted **by 10:30** on the stated day, half an hour before the studio starts at 11:00. No Saturday deadline.

| Homework | Domain | Released | Due |
|---|---|---|---|
| HW1 | Energy — rural solar micro-grids | Tue 5 Jan | **Thu 7 Jan 10:30** |
| HW2 | Telecom — teleportation analogy (not a security protocol) | Thu 7 Jan | **Mon 11 Jan 10:30** |
| HW3 | Agriculture — crop choice | Mon 11 Jan | **Wed 13 Jan 10:30** |
| HW4 | Health — illustrative VQE toy Hamiltonian | Tue 12 Jan | **Fri 15 Jan 10:30** |
| HW5 | Materials — toy Hamiltonian noise and ZNE | Mon 18 Jan | **Wed 20 Jan 10:30** |

Late policy: see the *Policies* section of the syllabus (`Course4_Quantum_Computing_Programming.md`).

---

## 5. Assessment

| Component | Weight | Detail |
|---|---:|---|
| Participation | **10 %** | Warm-ups 4 % + orals 4 % + debug clinic 2 % |
| Homeworks HW1–HW5 | **40 %** | 8 % each |
| Pair mini-project | **30 %** | Code 15 % + pitch 10 % + peer review 5 % |
| Final practical quiz | **20 %** | 45 min, 3-gate `QNode` unaided + QIS post-test |

**Oral marking scheme:** 3 criteria × 0–3 = 0–9; conversion `score / 9 × 4` for the 4 % of the orals component.

**Peer review:** 4 criteria × 1–5 = 0–20; conversion `total / 20 × 5` for the 5 % of the peer review component.

---

## 6. Orals and mini-project

### Orals (days 5 and 10)

| Item | Value |
|---|---|
| Dates | **Fri 8 Jan** (day 5) and **Fri 15 Jan** (day 10) |
| Organisation | **In parallel**, 4 students per tutor, **20 min per tutor** |
| Giresse | Pairs 1–2 (4 students) |
| Abraham | Pairs 3–4 (4 students) |
| Myke-Vital | Spot checks / support |
| Format | 5-min code walkthrough + 2–3 questions from the viva bank |
| Absence | Justified: retake within 48 h with another tutor; unjustified: 0 |

### Mini-project

| Stage | Date |
|---|---|
| Topic choice (asynchronous form) | **Fri 15 Jan, before 13:00** |
| Supervised labs / check-ins | **Wed 20 – Thu 21 Jan** |
| Final submission (notebook + PDF + peer form) | **Fri 22 Jan, 10:30** |
| Presentations | **Fri 22 Jan, 12:00–12:40** |

Pitch format: **4 pairs × 10 min = 7 min presentation + 3 min Q&A**.

---

## 7. Technical environment

| Item | Value |
|---|---|
| Machines | **10 Debian laptops**: 8 students + 2 AIMS tutors |
| Personal machines | The lead instructor and the associated tutor use their own machines |
| Architecture | x86_64, CPU only, **no GPU, no cloud** |
| Minimum RAM | 4 GB (8 GB recommended) |
| Disk | 5 GB free minimum |
| Python | **3.12+** (course baseline; `environment_course4.yml` pins `python=3.12`) |
| Stack | `pennylane==0.45.1`, `numpy==2.5.5`, `matplotlib>=3.8`, `jupyterlab>=4.0`, `ipykernel>=6.25`, `pytest==9.2.0` |
| Offline mode | USB bundle + wheelhouse; see `setup/IT_Debian_Install_Guide.md` |

**Pin rule:** `pennylane==0.45.1` + `numpy==2.5.5` is the **supported** combination. Do not widen it without re-running `make test` and `make grade`, then updating `solutions/Solutions_Reference.md` and this file. Execution is also verified on `numpy 2.2.6` (the course laptop) and on `pennylane 0.44.0 / numpy 1.26.4`, with no support commitment for those combinations.

---

## 8. QIS probes and Hake

| Probe | Misconception | Associated quiz item |
|---|---|---|
| P1 | Superposition = hidden coin | W1D2 Q1 |
| P2 | Quantum speedup = classical parallelism | W1D4 Q1 / W2D1 Q2 |
| P3 | Entanglement = faster-than-light signal | W1D5 Q2 |
| P4 | Superposition = statistical noise (includes the Bloch/entanglement illusion) | W3D1–D2 Q2; Bloch → W1D3 Q4 |

**Hake bands:** low `< 0.3`; medium `0.3–0.7`; high `> 0.7`.

The pre-test is administered on day 0 (ungraded); the post-test is embedded in the final quiz. Data are anonymised before analysis.

---

## 9. Contacts and related documents

- Syllabus: [`Course4_Quantum_Computing_Programming.md`](Course4_Quantum_Computing_Programming.md)
- Tutor guide: [`Tutor_Guide.md`](Tutor_Guide.md)
- Runsheet: [`Instructor_Runsheet_15Days.md`](Instructor_Runsheet_15Days.md)
- Document index: [`INDEX.md`](INDEX.md)
- Installation: [`setup/IT_Debian_Install_Guide.md`](setup/IT_Debian_Install_Guide.md)

---

## 10. Updating this sheet

1. Edit **this file first** for any date, deadline, weight, schedule or hardware figure.
2. Propagate to the affected documents (syllabus, README, runsheet, tutor guide, IT emails).
3. Check consistency with `analyze_learning_gains.py` and `grade_submissions.py` if the weights change.
4. Add a line to [`CHANGELOG.md`](CHANGELOG.md) and update the date above.
