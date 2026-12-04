# Offline & Browser Interactive Visualization Companions (Week 1–2)

> **Audience:** students and tutors · **Version:** 2027.2 · **Last updated:** 2026-12-02
> **Source of truth:** [`../FACTS.md`](../FACTS.md)

Our main studio visualization tools are the **3D Bloch vectors** in pure Python ([`utils/bloch_viz.py`](../utils/bloch_viz.py)) and the **Phase Disks** ([`utils/quantum_viz.py`](../utils/quantum_viz.py)). When a student gets stuck on relative phase, interference, or multi-qubit entanglement, the two educational tools below run immediately in a browser, **with no installation**.

---

## 1. Quirk (single-file HTML quantum circuit simulator)

* **Source:** open-source drag-and-drop simulator by Craig Gidney ([`algassert.com/quirk`](https://algassert.com/quirk)).
* **License:** Apache 2.0 (see [`../LICENSE`](../LICENSE)).
* **Why it helps:** it displays **probability bars, phase disks, and per-wire Bloch spheres** in real time as you drag gates. A `CNOT` after `H` immediately shows the entangled qubit's Bloch sphere shrinking to the centre ($\|\vec{r}_0\| = 0$).
* **Tested version:** static build `quirk.html` (December 2026), Firefox ESR and Chromium on Debian 12/13.
* **Offline option:** the `quirk.html` file is downloaded automatically by [`build_offline_usb.sh`](build_offline_usb.sh) (the `QUIRK_URL` variable can be overridden) and placed in `usb_bundle/`. Students open it directly in Firefox/Chromium, **with no internet and no installation**.

### Three 5-minute remediation exercises in Quirk

1. **Confront the hidden-coin illusion:** drag `H` then `H` onto wire 0 — the statevector returns to `|0⟩` with 100% certainty.
2. **See the unified $|B_{xy}\rangle$ basis:** place `X` gates before `H` + `CNOT` on wires 0–1; vary $(x, y) \in \{0,1\}^2$ and watch the phase disk rotate by $180^\circ$ while both individual Bloch spheres shrink to `(0, 0, 0)`.
3. **Deutsch phase kickback:** put wire 1 into $|-\rangle$ (`X` then `H`), apply `H` on wire 0, then toggle a `CNOT([0,1])` oracle to see the $180^\circ$ phase come back onto wire 0.

---

## 2. QuVis (University of St Andrews Quantum Mechanics Visualization)

* **Source:** [`st-andrews.ac.uk/physics/quvis/`](https://www.st-andrews.ac.uk/physics/quvis/) (HTML5 simulations).
* **License:** CC BY-NC-SA 4.0 (non-commercial educational use; see [`../LICENSE`](../LICENSE)).
* **Offline availability:** QuVis is an interactive website; there is no single-file equivalent to Quirk. For offline use, download the desired pages/modules **before** the block and open them through a small local server (see §3). Test each module in the target browser.
* **Recommended modules for Weeks 1–2:**
  * *Superposition & Measurement* (days 1–2, before `qml.probs` vs `qml.counts`)
  * *Mach–Zehnder Interferometer* (day 4, bridge to Deutsch)
  * *Bell States & Non-Locality* (day 2 and HW1, complement to $|B_{11}\rangle$)

---

## 3. Local server fallback (if `file://` is blocked)

Some browsers restrict local files or JavaScript modules. From the folder containing the files:

```bash
cd /media/USB/usb_bundle
python3 -m http.server 8000
```

Then open `http://localhost:8000/quirk.html` (or the QuVis folder). Stop with `Ctrl+C`. No internet connection is required.

---

## 4. USB checklist

- [ ] `usb_bundle/quirk.html` is present and opens an empty circuit in Firefox.
- [ ] `usb_bundle/` contains `setup/`, `utils/`, `tests/`, `wheelhouse/`.
- [ ] The selected QuVis modules are copied locally (if used).
- [ ] Tested on a Debian 12 laptop **and** a Debian 13 one.
- [ ] A `python3 -m http.server 8000` fallback is documented for tutors.

---

## 5. Pedagogical note

Quirk and QuVis are **conceptual compasses**, not development environments. The course code remains PennyLane: every result observed in Quirk must be reproduced in a `QNode` and verified by an `assert` or a computed probability.
