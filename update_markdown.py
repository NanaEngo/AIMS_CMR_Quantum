import json

notebook_path = "Week3/Lab31_Hybrid_Quantum_Neural_Networks.ipynb"

with open(notebook_path, 'r') as f:
    nb = json.load(f)

# Content to Update

# 1. Update Intro (Cell Index ~6 in Part 1 section)
# We search for "### Variational Quantum Thermalizer (VQT) perspective"
new_intro_text = [
    "## Part 1: Physical Science Case - Thermal State preparation\n",
    "\n",
    "* **Goal**: Learn a quantum circuit that prepares the **Thermal (Gibbs) State** of a single qubit at a specific temperature using the **Variational Quantum Thermalizer (VQT)** algorithm.\n",
    "\n",
    "* **Scientific context.**\n",
    "In Statistical Physics, a system in thermal equilibrium with a heat bath at temperature $ is described by the **Gibbs State**:\n",
    "6076\mathtt{\rho}_{thermal} = \frac{e^{-\beta \mathtt{H}}}{Z}6076\n",
    "where $\beta = 1/k_B T$ is the inverse temperature and  = \text{Tr}(e^{-\beta \mathtt{H}})$ is the partition function.\n",
    "\n",
    "### Case Study: Qubit in a magnetic field\n",
    "Consider a single spin-1/2 particle (qubit) in a magnetic field pointing along the $ axis. Typical Hamiltonian:\n",
    "6076\mathtt{H} = -\frac{B}{2} \mathtt{Z}.6076\n",
    "Setting =1$ for simplicity, the thermal state is a mixed state.\n",
    "\n",
    "### Variational Quantum Thermalizer (VQT) perspective\n",
    "\n",
    "We will implement the **VQT** framework directly. In VQT, we minimize the **Helmholtz Free Energy**:\n",
    "6076\mathcal{L}(\theta) = \beta \langle \mathtt{H} \rangle_{\theta} - S(\mathtt{\rho}_{\theta}) ,6076\n",
    "where,\n",
    "-   $\langle \mathtt{H} \rangle_{\theta}$ is the expected energy of the system.\n",
    "-   (\mathtt{\rho}_{\theta}) = -\text{Tr}(\mathtt{\rho} \ln \mathtt{\rho})$ is the **Von Neumann Entropy**.\n",
    "\n",
    "* **Why entropy?**\n",
    "Entropy measures the uncertainty or \"mixedness\" of the state. Because our 3-qubit circuit entangles the target qubit with ancillas, the reduced state of the target qubit becomes mixed, and its entropy increases. The thermal state is the unique state that balances low energy with high entropy for a given temperature."
]

# 2. Update Strategy (Cell Index ~8)
# We search for "### Implementation strategy - Thermal state preparation"
new_strategy_text = [
    "### Implementation strategy - Thermal state preparation\n",
    "\n",
    "We will optimize the parameters $\mathtt{\{ \theta \}}$ of a quantum circuit to prepare the thermal state $\mathtt{\rho}_{thermal}(\beta)$ for a given inverse temperature $\beta$.\n",
    "\n",
    "**The workflow**\n",
    "1.  **Define physics parameters**: Choose an inverse temperature (e.g., $\beta = 1.5$) and calculate the theoretical target Bloch vector  = \tanh(\beta/2)$ for verification only.\n",
    "2.  **Circuit construction**: We utilize the **Purification** principle (*Church of the Larger Hilbert Space*). A 3-qubit circuit is used where wire 0 is the physical system and wires 1-2 are **ancillas** representing the heat bath. By creating **entanglement** between the system and ancillas, we ensure that while the global 3-qubit state is pure, the reduced state on wire 0 is the desired mixed Gibbs state.\n",
    "3.  **Variational optimization**: We use **PyTorch** and its  engine. The **Cost Function** is the **Helmholtz Free Energy** $\mathcal{L} = \beta E - S$. We implement a custom loss function that calculates both the Energy (from PauliZ expectation) and Von Neumann Entropy (from the density matrix eigenvalues). Minimizing this free energy naturally drives the system to the thermal state.\n",
    "4.  **Verification**: Confirm that the learned rotation angles correctly reproduce the expected thermal magnetization $\braket{\mathtt{Z}}$."
]

# 3. Update Analysis (Cell after optimization)
# Search for "#### Result analysis  - Convergence"
new_analysis_text = [
    "#### Result analysis  - Convergence\n",
    "\n",
    "Observe the **Cost** decreasing over the optimization steps. \n",
    "-   **Dynamics**: The cost represents the **Free Energy** of the system. As it decreases, the system relaxes from a random high-energy state into its thermal equilibrium state determined by $\beta$. \n",
    "-   **Adam Optimizer**: Initially, the cost drops quickly as the Adam optimizer adjusts the rotation angles. As it stabilizes, the circuit has successfully \"learned\" the parameters needed to recreate the target mixed state on wire 0."
]

cells_updated = 0

for cell in nb['cells']:
    if cell['cell_type'] == 'markdown':
        source_text = "".join(cell['source'])
        
        if "### Variational Quantum Thermalizer (VQT) perspective" in source_text:
            cell['source'] = new_intro_text
            cells_updated += 1
            print("Updated Intro Cell")
            
        elif "### Implementation strategy - Thermal state preparation" in source_text:
            cell['source'] = new_strategy_text
            cells_updated += 1
            print("Updated Strategy Cell")
            
        elif "#### Result analysis  - Convergence" in source_text:
            cell['source'] = new_analysis_text
            cells_updated += 1
            print("Updated Analysis Cell")

if cells_updated > 0:
    with open(notebook_path, 'w') as f:
        json.dump(nb, f, indent=1)
    print(f"Successfully updated {cells_updated} cells.")
else:
    print("No matching cells found to update.")

