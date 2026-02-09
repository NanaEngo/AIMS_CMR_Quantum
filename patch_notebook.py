import json
import os
import numpy as np # Used in f-string in text but not executed here, just text.

nb_path = 'Week3/Lab31_Hybrid_Quantum_Neural_Networks.ipynb'

print(f"Opening notebook at {nb_path}...")
with open(nb_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

# Define new contents
# We will PREPEND the new VQT theory to the existing optimization markdown, or replace it?
# The plan said "Add a new section". Let's append it to the cell '9fa55ef3' or insert a new cell.
# The previous cell '9fa55ef3' describes L2 distance. We probably want to CHANGE it to describe VQT or Add VQT context.
# Let's REPLACE the L2 description cell with VQT description to match the code change.

theory_markdown = [
    "#### 3. Variational Optimization (VQT)\\n",
    "\\n",
    "In this advanced section, we implement the full **Variational Quantum Thermalizer (VQT)** algorithm.\\n",
    "Instead of minimizing the distance to a known target (as in the simple example), we minimize the **Helmholtz Free Energy** directly:\\n",
    "$$ \\mathcal{L}(\\theta) = \\beta \\langle H \\rangle - S(\\rho_\\theta) $$\\n",
    "\\n",
    "where:\\n",
    "- $\\beta = 1/T$ is the inverse temperature.\\n",
    "- $\\langle H \\rangle$ is the expected energy.\\n",
    "- $S(\\rho) = -\\text{Tr}(\\rho \\ln \\rho)$ is the Von Neumann entropy of the prepared state.\\n",
    "\\n",
    "This allows the circuit to \"learn\" the thermal state purely from the Hamiltonian and temperature, without needing to know the answer beforehand."
]

cost_code = [
    "# 3. VQT Cost Function: Helmholtz Free Energy\\n",
    "# F = E - TS\\n",
    "# We minimize F = beta * <H> - S\\n",
    "\\n",
    "def von_neumann_entropy(bloch_v):\\n",
    "    \"\"\"\\n",
    "    Calculates Von Neumann Entropy from Bloch vector length r.\\n",
    "    S = - sum(lambda_i * ln(lambda_i))\\n",
    "    eigenvalues lambda = (1 +/- r) / 2\\n",
    "    \"\"\"\\n",
    "    r = torch.norm(bloch_v)\\n",
    "    # Add epsilon to avoid log(0)\\n",
    "    epsilon = 1e-8\\n",
    "    \\n",
    "    # Purity check: r<=1 is guaranteed for physical states, but optimization might overshoot slightly numerically\\n",
    "    # We clip r to 1.0 - epsilon just in case\\n",
    "    r_clipped = torch.clamp(r, 0.0, 1.0 - epsilon)\\n",
    "    \\n",
    "    lambda_plus = (1 + r_clipped) / 2\\n",
    "    lambda_minus = (1 - r_clipped) / 2\\n",
    "    \\n",
    "    # S = - tr(rho ln rho)\\n",
    "    entropy = -(lambda_plus * torch.log(lambda_plus + epsilon) + \\n",
    "                lambda_minus * torch.log(lambda_minus + epsilon))\\n",
    "    return entropy\\n",
    "\\n",
    "def cost_vqt(params):\\n",
    "    \"\"\"\\n",
    "    VQT Cost Function: F = beta * <H> - S\\n",
    "    We minimize F.\\n",
    "    Hamiltonian H = -1/2 Z. So <H> = -0.5 * <Z> = -0.5 * r_z\\n",
    "    \"\"\"\\n",
    "    expectations = circuit_state(params)\\n",
    "    current_bloch_v = torch.stack(expectations)\\n",
    "    \\n",
    "    # Extract r_z (3rd component)\\n",
    "    rz = current_bloch_v[2]\\n",
    "    \\n",
    "    # Energy <H>\\n",
    "    energy = -0.5 * rz\\n",
    "    \\n",
    "    # Entropy S\\n",
    "    entropy = von_neumann_entropy(current_bloch_v)\\n",
    "    \\n",
    "    # Free Energy Cost (dimensionless version: beta*F)\\n",
    "    # cost = beta * E - S\\n",
    "    cost = beta * energy - entropy\\n",
    "    \\n",
    "    return cost"
]

opt_code = [
    "# Initialize Parameters randomly\\n",
    "init_params_np = np.random.normal(0, np.pi, (3, 2, 3))\\n",
    "params = Variable(torch.tensor(init_params_np), requires_grad=True)\\n",
    "\\n",
    "opt = torch.optim.Adam([params], lr=0.1)\\n",
    "loss_history = []\\n",
    "rz_history = []\\n",
    "\\n",
    "print(\"Optimizing State Preparation using VQT (Free Energy)...\")\\n",
    "for step in range(100):\\n",
    "    opt.zero_grad()\\n",
    "    loss = cost_vqt(params)\\n",
    "    loss.backward()\\n",
    "    opt.step()\\n",
    "    \\n",
    "    loss_history.append(loss.item())\\n",
    "    \\n",
    "    # Track r_z to see convergence to tanh(beta/2)\\n",
    "    current_expectations = circuit_state(params)\\n",
    "    current_rz = current_expectations[2].detach().item()\\n",
    "    rz_history.append(current_rz)\\n",
    "    \\n",
    "    if (step + 1) % 10 == 0:\\n",
    "        print(f\"Step {step+1}: Cost = {loss.item():.4f}, r_z = {current_rz:.4f}\")\\n",
    "\\n",
    "print(\"State Optimization Complete.\")\\n",
    "\\n",
    "# Visualization: Cost and r_z Convergence\\n",
    "plt.figure(figsize=(10, 4))\\n",
    "\\n",
    "# Plot 1: Cost\\n",
    "plt.subplot(1, 2, 1)\\n",
    "plt.plot(loss_history, color='royalblue', lw=2)\\n",
    "plt.title(\"VQT Free Energy Minimization\")\\n",
    "plt.xlabel(\"Optimization Step\")\\n",
    "plt.ylabel(\"Free Energy Cost\")\\n",
    "plt.grid(True, linestyle='--', alpha=0.6)\\n",
    "\\n",
    "# Plot 2: Magnetization r_z\\n",
    "plt.subplot(1, 2, 2)\\n",
    "plt.plot(rz_history, color='darkorange', lw=2, label='Prepared r_z')\\n",
    "plt.axhline(y=np.tanh(beta/2), color='green', linestyle='--', label=f'Target ({np.tanh(beta/2):.3f})')\\n",
    "plt.title(\"Magnetization Convergence\")\\n",
    "plt.xlabel(\"Optimization Step\")\\n",
    "plt.ylabel(\"Excpectation <Z>\")\\n",
    "plt.legend()\\n",
    "plt.grid(True, linestyle='--', alpha=0.6)\\n",
    "\\n",
    "plt.tight_layout()\\n",
    "plt.show()"
]

# Apply changes
modifications = 0
for cell in nb['cells']:
    if cell.get('id') == '9fa55ef3': # Markdown optimization description
        cell['source'] = theory_markdown
        modifications += 1
    elif cell.get('id') == '7bd6a196': # Cost function -> cost_vqt
        cell['source'] = cost_code
        modifications += 1
    elif cell.get('id') == 'd8f71d1f': # Optimization loop
        cell['source'] = opt_code
        modifications += 1

if modifications == 3:
    print("Successfully patched 3 cells.")
    with open(nb_path, 'w', encoding='utf-8') as f:
        json.dump(nb, f, indent=1)
else:
    print(f"Error: Expected 3 modifications, but found {modifications}. Check Notebook IDs.")
    # Debug: print IDs found nearby if failed
    # for c in nb['cells']: print(c.get('id'))
    exit(1)
