# Email Template — Software Requirements for AIMS-Cameroon IT & Academic Team

> **Audience:** AIMS management / IT team · **Version:** 2027.1 · **Last updated:** 2026-12-02
> **Source of truth:** [`../FACTS.md`](../FACTS.md) · **Response requested before:** **15 December 2026**.

---

## Email (Primary)

**To:** Dr. Daniel Duviol Tcheutia (`daniel.tcheutia@aims-cameroon.org`), AIMS-Cameroon IT Team  
**Cc:** Giresse (`alain.tene@aims-cameroon.org`), Abraham Ponra (`abraham.ponra@aims-cameroon.org`), Sao Temgoua Myke-Vital (Associated Tutor, PhD Student)  
**Subject:** Software & Laptop Setup for Course 4 — Quantum Computing and Programming (teaching 4–22 January 2027)

Dear Dr. Tcheutia and AIMS-Cameroon IT Team,

Thank you again for the invitation to deliver **Course 4: Quantum Computing and Programming** (Review Block 3, **teaching 4–22 January 2027**, 11:00–13:00 daily in Classroom 3; Saturday 23 January is a departure/feedback buffer with no teaching).

In response to your invitation letter requesting the software list for the **10 Debian laptops (8 student + 2 AIMS tutor)**, I have kept the stack **minimal, CPU-only, and 100% open source** (no GPU, no Qiskit, no external cloud quantum hardware account):

* **Python:** **3.12+** (course baseline; `python3`, `python3-pip`, `python3-venv`)
* **Packages (`setup/requirements-course4.txt`):**
  * `pennylane==0.45.1`
  * `numpy>=2.0.0`
  * `matplotlib>=3.8.0`
  * `jupyterlab>=4.0.0`
  * `ipykernel>=6.25.0`
  * `pytest>=8.0.0`

### Machine requirements

| Item | Requirement |
|---|---|
| Laptops | **10** (8 student + 2 tutor) |
| OS | Debian 12 or 13, x86_64 |
| RAM | **4 GB minimum** (8 GB recommended) |
| Free disk | **5 GB** (venv + wheelhouse + notebooks) |
| GPU / cloud | **None** |
| Admin rights | Needed once for `apt` and USB mounting; daily use is unprivileged |

### Recommended Installation (`venv` — lightweight & offline-ready)
1. **Standard online install on each Debian laptop:**
   ```bash
   bash setup/install_student_debian.sh
   ```
2. **Offline USB backup (recommended in case of campus bandwidth drops):**
   Run `bash setup/build_offline_usb.sh` once on a connected machine to generate `usb_bundle/wheelhouse/`, copy it onto a USB stick, and run on each student laptop:
   ```bash
   bash setup/install_student_debian.sh --offline /path/to/usb_bundle/wheelhouse
   ```

*(Note: If the IT team prefers unifying the RB3 Quantum Computing environment with RB4 Computational Material Sciences using `mamba`/`micromamba`, an equivalent `setup/environment-course4.yml` is also included. On Debian 12, whose system Python is 3.11, the `micromamba` option is the simplest way to obtain Python 3.12.)*

Both methods automatically execute `setup/smoke_test.py` and print **`ALL SMOKE TESTS PASSED!`** when the laptop is ready.

### Fallback if `pip` fails

1. Re-run with the offline wheelhouse: `bash setup/install_student_debian.sh --offline usb_bundle/wheelhouse`.
2. If the failure is a Python version mismatch, use the `micromamba` option:
   ```bash
   micromamba create -f setup/environment-course4.yml -y
   micromamba activate aims_qc2027
   ```
3. If a specific wheel is missing, send us the full error message; do not upgrade/downgrade NumPy manually.

### Test date and attachments

Please run the smoke test on **Monday 4 January 2027 before 11:00** and confirm the 10 laptops. Attachments:

- `setup/requirements-course4.txt`
- `setup/environment-course4.yml`
- `setup/install_student_debian.sh`
- `setup/build_offline_usb.sh`
- `setup/smoke_test.py`
- `setup/IT_Debian_Install_Guide.md`

Warm regards,  
**Prof. Serge Guy Nana Engo**  
Department of Physics, Faculty of Science, University of Yaoundé I
