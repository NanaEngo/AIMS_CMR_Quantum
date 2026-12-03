# AIMS CMR Quantum

Course materials for **Quantum Computing and Programming** (Course 4), AIMS-Cameroon, Quantum Stream.

This repository currently publishes the **core course documents and the setup toolkit**. The full teaching package — notebooks, labs, homeworks, projects, assessments, solutions, and slides — is maintained separately and will be added progressively.

## Published documents

| Document | Audience | Purpose |
|---|---|---|
| [`FACTS.md`](FACTS.md) | All | Canonical dates, deadlines, weights, schedule, hardware, and contacts |
| [`Tutor_Guide.md`](Tutor_Guide.md) | Tutors | PRIMM facilitation playbook, misconceptions, oral walkthroughs, and pitfalls |
| [`Course4_Quantum_Computing_Programming_V2027.pdf`](Course4_Quantum_Computing_Programming_V2027.pdf) | Students | Full syllabus (PDF) |
| [`setup/`](setup/) | Instructors / IT | Installation scripts, environment files, IT guide, and email template |
| [`slides/`](slides/) | Students / Instructors | Projected decks and the A4 cheat sheet (see below) |
| [`LICENSE`](LICENSE) | All | CC BY 4.0 for course content; MIT for code |

## Slides (student-facing)

Published decks in [`slides/`](slides/), also shipped in `releases/AIMS_QC_2027_STUDENT.zip`
(the warm-up deck is instructor-only):

| Deck | Length | Use |
|---|---|---|
| [`CheatSheet_PennyLane_2027.pdf`](slides/CheatSheet_PennyLane_2027.pdf) | 2 p. | A4 double-sided cheat sheet (gates, Bell basis, teleportation, ZNE) |
| [`Week1_Slides.pdf`](slides/Week1_Slides.pdf) | 15 p. | Qubits, gates, measurement, Deutsch, teleportation |
| [`Week2_Slides.pdf`](slides/Week2_Slides.pdf) | 10 p. | Grover, VQE, circuit debugging |
| [`Week3_Slides.pdf`](slides/Week3_Slides.pdf) | 11 p. | NISQ noise, purity, ZNE, QEC bridge, projects |
| [`Derivations_Express_Slides.pdf`](slides/Derivations_Express_Slides.pdf) | 9 p. | The six paper derivations, for revision (no dedicated class slot) |
| [`QFT_QPE_Shor_TakeHome_Slide.pdf`](slides/QFT_QPE_Shor_TakeHome_Slide.pdf) | 1 p. | Take-home: QFT, QPE, Shor versus NISQ |

`Warmup_Quizzes_Slides.pdf` (47 frames) is instructor-only and is not in the student archive.
Rebuild all decks with `make slides`.

## Course at a glance

- **Course:** Course 4 — *Quantum Computing and Programming* (V2027)
- **Institution:** AIMS-Cameroon (Limbe), Quantum Stream
- **Block:** Review Block 3
- **Teaching days:** Monday 4 – Friday 22 January 2027 (15 working days)
- **Buffer:** Saturday 23 January 2027 — departure/feedback, no teaching
- **Daily schedule:** 11:00–13:00, Classroom 3 (2nd floor SF)
- **Cohort:** 8 students = 4 pairs
- **Lead instructor:** Prof. Serge Guy Nana Engo (University of Yaoundé I)
- **AIMS tutors:** Giresse and Abraham Ponra
- **Associated tutor:** Sao Temgoua Myke-Vital
- **Stack:** Python 3.12+, `pennylane==0.45.1`, NumPy 2.x, Matplotlib, JupyterLab, pytest
- **Hardware:** 10 Debian laptops (8 student + 2 tutor), CPU-only, no GPU or cloud

## Repository scope

Only the documents and setup files listed above are published at this stage. `FACTS.md` and `Tutor_Guide.md` may link to notebooks, assessment files, or other documents that are **not yet part of this repository**; those links will resolve when the complete course package is released.

## License

Course content is released under **CC BY 4.0**; code is released under the **MIT License**. See [`LICENSE`](LICENSE).

## Contact

Prof. Serge Guy Nana Engo — `serge.nana-engo@facsciences-uy1.cm`
