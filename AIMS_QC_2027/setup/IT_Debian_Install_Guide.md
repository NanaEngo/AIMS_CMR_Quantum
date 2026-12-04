# IT Installation Guide — Debian Laptops (AIMS-Cameroon, teaching 4–22 Jan 2027)

> **Audience:** AIMS IT team and tutors · **Version:** 2027.2 · **Last updated:** 2026-12-03
> **Source of truth:** [`../FACTS.md`](../FACTS.md)

**Course:** Course 4 — *Quantum Computing and Programming* (Review Block 3, teaching **4–22 January 2027**; Saturday 23 = departure/feedback buffer).  
**Fleet:** **10 Debian laptops** (8 students + 2 AIMS tutors). The lead instructor and the associated tutor use their own machines.  
**Hardware:** x86_64, **4 GB RAM minimum** (8 GB recommended), **5 GB free disk**, **no GPU, no cloud account**.

---

## 1. Verified version matrix

| Component | Course version | Notes |
|---|---|---|
| Debian | 12 (bookworm) or 13 (trixie) | x86_64 only |
| Python | **3.12+** | Debian 13 ships 3.13; Debian 12 ships 3.11 → see §3 |
| PennyLane | **0.45.1** (exact) | Do not install 0.44 or an unpinned version |
| NumPy | **2.5.5** (exact) | PennyLane 0.45.1 requires NumPy 2.x; never downgrade |
| Matplotlib | >= 3.8 | Headless figures (`Agg`) |
| JupyterLab | >= 4.0 | Studio interface |
| ipykernel | >= 6.25 | Kernel `aims_qc2027` |
| pytest | **9.2.0** (exact) | Invariant suite |

**Principle:** the course is validated on **Python 3.12.13 + PennyLane 0.45.1 + NumPy 2.5.5 + pytest 9.2.0**. Any other combination must be tested with `setup/smoke_test.py` before 4 January 2027.

---

## 2. Choosing between `venv` and `micromamba`

| Criterion | `venv` + `pip` | `micromamba` |
|---|---|---|
| **Built into Debian** | Yes (`python3-venv`), no extra binary | Requires `micromamba` (~15 MB) |
| **Disk footprint** | ~20–30 MB overhead | ~500 MB–1 GB (base + cache) |
| **PATH impact** | None; `source ~/aims_qc2027/bin/activate` | Hook in `~/.bashrc` unless using `micromamba run` |
| **Python 3.12 on Debian 12** | Requires a separate Python 3.12 | **Immediate pin `python=3.12`** |
| **C/BLAS/MPI libraries** | Depends on the PyPI wheels | Precompiled `conda-forge` channels |
| **Offline deployment** | `pip download` + wheelhouse | `conda-pack` + `conda-unpack` |
| **Recommendation** | **Default for Course 4 alone** | **Choice for Debian 12 or a unified RB3+RB4 environment** |

---

## 3. Option A — `venv` + `pip` (recommended if Python 3.12+ is available)

### 3.1 Debian 13 (built-in Python 3.13)

```bash
sudo apt-get update
sudo apt-get install -y python3 python3-pip python3-venv
python3 --version          # must print 3.13.x

cd /path/to/AIMS_QC_2027
bash setup/install_student_debian.sh
source ~/aims_qc2027/bin/activate
python setup/smoke_test.py
```

### 3.2 Debian 12 (system Python 3.11)

The script refuses Python < 3.12. Two solutions:

**A. Use `micromamba` (recommended, see §4).**

**B. Provide an explicit Python 3.12** (trusted source, `uv`, or backports if available), then:

```bash
python3.12 --version       # must print 3.12.x
cd /path/to/AIMS_QC_2027
PYTHON_BIN=python3.12 bash setup/install_student_debian.sh
```

Do not bypass the check with `PYTHON_BIN=python3` if `python3` is 3.11: the course would not support that combination.

### 3.3 Kernel verification

```bash
source ~/aims_qc2027/bin/activate
jupyter kernelspec list
# must contain: aims_qc2027  .../kernels/aims_qc2027
python -c "import pennylane, numpy; print(pennylane.__version__, numpy.__version__)"
# expected: 0.45.1 2.x.x
```

In JupyterLab, select **“AIMS QC 2027 (PennyLane)”** in the top right.

---

## 4. Option B — `micromamba` (Debian 12 or RB3+RB4 environment)

### 4.1 Online

```bash
# Install micromamba if absent (static binary)
"${SHELL}" <(curl -L micro.mamba.pm/install.sh)

cd /path/to/AIMS_QC_2027
micromamba create -f setup/environment_course4.yml -y
micromamba activate aims_qc2027
python -m ipykernel install --user --name aims_qc2027 --display-name "AIMS QC 2027 (PennyLane)"
python setup/smoke_test.py
```

### 4.2 Offline via `conda-pack`

On an online Debian x86_64 machine, **same OS and same architecture** as the laptops:

```bash
micromamba create -f setup/environment_course4.yml -y
micromamba install -n aims_qc2027 conda-pack -c conda-forge -y
conda-pack -n aims_qc2027 -o aims_qc2027_debian.tar.gz
sha256sum aims_qc2027_debian.tar.gz > aims_qc2027_debian.tar.gz.sha256
```

On each laptop:

```bash
sha256sum -c aims_qc2027_debian.tar.gz.sha256
mkdir -p ~/aims_qc2027
tar -xzf aims_qc2027_debian.tar.gz -C ~/aims_qc2027
source ~/aims_qc2027/bin/activate
conda-unpack
python -m ipykernel install --user --name aims_qc2027 --display-name "AIMS QC 2027 (PennyLane)"
python setup/smoke_test.py
```

**Limitation:** `conda-pack` is not portable across OSes/architectures (Linux x86_64 → Linux x86_64 only). It can also fail if absolute paths are already baked in; `conda-unpack` fixes them, but test on one laptop before duplicating.

---

## 5. Offline wheelhouse (`venv`)

### 5.1 Building the wheelhouse

On a **Linux x86_64 machine with the same Python 3.12** as the laptops:

```bash
cd /path/to/AIMS_QC_2027
bash setup/build_offline_usb.sh
# produces usb_bundle/wheelhouse/ + setup/ + utils/ + tests/
```

Or manually:

```bash
python3.12 -m pip download -r setup/requirements_course4.txt \
  -d usb_bundle/wheelhouse --only-binary=:all: --prefer-binary
```

**Pitfalls:**
- `pip download` only fetches wheels compatible with the **current** platform. A wheelhouse built on macOS or Windows will not work on Debian.
- The minor Python version must match (3.12 ↔ 3.12) for binary wheels (`numpy`, `matplotlib`).
- `--only-binary=:all:` avoids source tarballs that would require a compiler.
- Always test the offline install on **one** laptop before deploying to all 10.

### 5.2 Installing offline

```bash
bash setup/install_student_debian.sh --offline /media/USB/usb_bundle/wheelhouse
```

### 5.3 Checking integrity

```bash
cd /media/USB/usb_bundle
sha256sum -c SHA256SUMS   # if generated
```

To generate the checksums:

```bash
find wheelhouse -type f -name '*.whl' -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS
```

---

## 6. Proxy, mirror, and network

If the campus uses a proxy:

```bash
export HTTP_PROXY="http://proxy.aims-cameroon.org:8080"
export HTTPS_PROXY="$HTTP_PROXY"
python3 -m pip install --proxy "$HTTP_PROXY" -r setup/requirements_course4.txt
```

For a local PyPI mirror:

```bash
python3 -m pip install -i https://pypi.aims-cameroon.org/simple -r setup/requirements_course4.txt
```

Never disable TLS verification (`--trusted-host`) without IT team approval.

---

## 7. Uninstall / rollback

```bash
# Deactivate the environment
deactivate 2>/dev/null || true

# Remove the venv
rm -rf ~/aims_qc2027

# Remove the Jupyter kernel
jupyter kernelspec remove aims_qc2027 -y

# Check that nothing remains
jupyter kernelspec list
```

For `micromamba`:

```bash
micromamba env remove -n aims_qc2027 -y
jupyter kernelspec remove aims_qc2027 -y
```

---

## 8. Estimated installation time

| Scenario | Time per laptop |
|---|---:|
| Online, Debian 13, decent network | 15–25 min |
| Online, Debian 12 + micromamba | 20–30 min |
| Offline, USB wheelhouse | ~10 min |
| Offline, `conda-pack` | ~10–15 min |
| Troubleshooting a stubborn laptop | 30–45 min |

Allow **half a day** for the 10 laptops, with at least two people.

---

## 9. Quick troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `externally-managed-environment` | Installing into the system Python | Always use `~/aims_qc2027` (venv or micromamba) |
| `ModuleNotFoundError: pennylane` | Wrong Jupyter kernel | Select “AIMS QC 2027 (PennyLane)”; check `jupyter kernelspec list` |
| `Python 3.11 detected` | Debian 12 | Use `micromamba` or `PYTHON_BIN=python3.12` |
| `numpy` 1.x installed | Manual downgrade | `python -m pip install "numpy>=2.0"`; never downgrade |
| `qml.DepolarizingChannel` ignored | `default.qubit` device | Switch to `default.mixed` |
| `pip download` fails on a wheel | Different platform/Python | Rebuild the wheelhouse on Debian x86_64 + Python 3.12 |
| `conda-unpack` fails | Absolute paths / different OS | Recreate the environment on an identical machine |
| The smoke test fails | Wrong version | Read the `FAILED` line; reinstall with the pinned requirements |

**Diagnostic command to send to the IT team:**

```bash
python3 --version
python -c "import pennylane, numpy, matplotlib, jupyterlab; print('PL', pennylane.__version__); print('NumPy', numpy.__version__)"
jupyter kernelspec list
```

---

## 10. Checklist before 4 January 2027

- [ ] 10 laptops inventoried (8 students + 2 tutors).
- [ ] Python 3.12+ confirmed on every machine.
- [ ] `pennylane==0.45.1`, `numpy==2.5.5` and `pytest==9.2.0` installed.
- [ ] Kernel `aims_qc2027` visible in JupyterLab.
- [ ] `python setup/smoke_test.py` prints `ALL SMOKE TESTS PASSED!`.
- [ ] USB wheelhouse tested on at least one laptop offline.
- [ ] `quirk.html` present on the USB stick (see [`Offline_Interactive_Tools.md`](Offline_Interactive_Tools.md)).
- [ ] One spare laptop configured.
