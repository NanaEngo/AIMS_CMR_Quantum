"""Smoke test for Course 4 (AIMS-Cameroon, Jan 2027).

Verifies that Python, NumPy, Matplotlib, and PennyLane core features
(QNode, |B_xy> Bell states, shots/counts, mid-circuit measurement + cond,
autograd VQE, default.mixed, qml.snapshots, and qml.density_matrix purity)
work cleanly on a Debian CPU-only laptop.
"""

import os
import sys
import warnings

warnings.filterwarnings("ignore", category=UserWarning)

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as onp
import pennylane as qml
from pennylane import numpy as np

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)
from utils.bloch_viz import bloch_coords_from_expvals, plot_bloch_vectors
from utils.quantum_viz import plot_grover_geometry, plot_phase_disks


def main() -> None:
    print(f"Python     : {sys.version.split()[0]}")
    print(f"NumPy      : {onp.__version__}")
    print(f"Matplotlib : {matplotlib.__version__}")
    print(f"PennyLane  : {qml.__version__}")

    # 1. Analytic Bell state |B_{00}> + mpl drawing
    dev = qml.device("default.qubit", wires=2)

    @qml.qnode(dev)
    def bell_b00():
        qml.Hadamard(wires=0)
        qml.CNOT(wires=[0, 1])
        return qml.probs(wires=[0, 1])

    probs = bell_b00()
    assert onp.allclose(probs, [0.5, 0.0, 0.0, 0.5], atol=1e-6), f"Unexpected |B_00> probs: {probs}"
    fig, _ = qml.draw_mpl(bell_b00)()
    plt.close(fig)

    # 2. Finite-shot sampling
    @qml.set_shots(500)
    @qml.qnode(dev)
    def bell_b00_counts():
        qml.Hadamard(wires=0)
        qml.CNOT(wires=[0, 1])
        return qml.counts(wires=[0, 1])

    counts = bell_b00_counts()
    assert sum(counts.values()) == 500, f"Expected 500 shots, got {counts}"

    # 3. Teleportation mid-circuit measurement + conditional gate
    dev_tel = qml.device("default.qubit", wires=3)

    @qml.qnode(dev_tel)
    def teleport_z(theta):
        qml.RY(theta, wires=0)
        qml.Hadamard(wires=1)
        qml.CNOT(wires=[1, 2])
        qml.CNOT(wires=[0, 1])
        qml.Hadamard(wires=0)
        m0 = qml.measure(0)
        m1 = qml.measure(1)
        qml.cond(m1, qml.PauliX)(2)
        qml.cond(m0, qml.PauliZ)(2)
        return qml.expval(qml.PauliZ(2))

    z_val = float(teleport_z(onp.pi / 3))
    assert abs(z_val - 0.5) < 1e-6, f"Teleportation failed: {z_val}"

    # 4. Autograd + VQE step
    H = 0.5 * qml.Z(0) - 0.5 * qml.Z(1) + 0.3 * (qml.X(0) @ qml.X(1))

    @qml.qnode(dev)
    def vqe(params):
        qml.RY(params[0], wires=0)
        qml.RY(params[1], wires=1)
        qml.CNOT(wires=[0, 1])
        return qml.expval(H)

    opt = qml.GradientDescentOptimizer(stepsize=0.2)
    p = np.array([0.2, 0.4], requires_grad=True)
    e0 = float(vqe(p))
    for _ in range(5):
        p = opt.step(vqe, p)
    e1 = float(vqe(p))
    assert e1 < e0, f"VQE did not descend: {e0} -> {e1}"

    # 5. Noisy density-matrix simulation
    dev_mix = qml.device("default.mixed", wires=2)

    @qml.qnode(dev_mix)
    def noisy_bell_b00(prob):
        qml.Hadamard(wires=0)
        qml.CNOT(wires=[0, 1])
        qml.DepolarizingChannel(prob, wires=0)
        return qml.expval(qml.Z(0) @ qml.Z(1))

    zz = float(noisy_bell_b00(0.1))
    assert 0.7 < zz < 0.95, f"Unexpected noisy <ZZ>: {zz}"

    # 6. qml.Snapshot + qml.snapshots checking |B_{11}> amplitudes
    @qml.qnode(dev)
    def bell_b11_snapshot():
        qml.PauliX(wires=0)
        qml.PauliX(wires=1)
        qml.Hadamard(wires=0)
        qml.CNOT(wires=[0, 1])
        qml.Snapshot("b11")
        return qml.probs(wires=[0, 1])

    snaps = qml.snapshots(bell_b11_snapshot)()
    expected_b11 = onp.array([0.0, 1.0 / onp.sqrt(2), -1.0 / onp.sqrt(2), 0.0])
    assert onp.allclose(snaps["b11"], expected_b11, atol=1e-6), f"Unexpected |B_11> snapshot: {snaps['b11']}"

    # 7. qml.density_matrix purity Tr(rho^2) < 1 under depolarizing noise
    @qml.qnode(dev_mix)
    def bell_b00_rho(prob):
        qml.Hadamard(wires=0)
        qml.CNOT(wires=[0, 1])
        qml.DepolarizingChannel(prob, wires=0)
        return qml.density_matrix(wires=[0, 1])

    rho_noisy = bell_b00_rho(0.1)
    purity = float(onp.real(onp.trace(rho_noisy @ rho_noisy)))
    assert purity < 1.0 - 1e-3, f"Expected mixed-state purity < 1, got {purity}"

    # 8. Pure-Matplotlib Bloch visualization helper
    vec_pure = bloch_coords_from_expvals(0.0, 0.0, 1.0)
    vec_mixed = bloch_coords_from_expvals(0.5, 0.0, 0.0)
    fig_bloch, _ = plot_bloch_vectors([vec_pure, vec_mixed], labels=["|0>", "Mixed"], title="Smoke Test")
    plt.close(fig_bloch)

    # 9. Pure-Matplotlib phase disks & Grover 2D geometry helpers
    fig_pd, _ = plot_phase_disks([1.0 / onp.sqrt(2), 0.0, 0.0, -1.0 / onp.sqrt(2)], title="Smoke |B_10>")
    plt.close(fig_pd)
    fig_gr, _ = plot_grover_geometry()
    plt.close(fig_gr)

    print("\nALL SMOKE TESTS PASSED! Ready for Course 4 (AIMS-Cameroon 2027).")


if __name__ == "__main__":
    main()
