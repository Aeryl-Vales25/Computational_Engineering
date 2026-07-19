import matplotlib
matplotlib.use('Agg')  # For headless environments

import numpy as np
import matplotlib.pyplot as plt
import os

# ============================================================
# Johnson-Cook Parameters (from Lesuer 2001) for 6061-T6
# ============================================================
A = 324e6      # 324 MPa -> Pa
B = 114e6      # 114 MPa -> Pa
n = 0.42
C = 0.002
strain_rate = 0.10      # s^-1 (matches paper's Fig. 5)
ref_strain_rate = 1.0   # s^-1

# ============================================================
# Elastic Properties (for the elastic region)
# ============================================================
E_mod = 69e9   # 69 GPa -> Pa
yield_stress = A      # 324 MPa -> Pa
yield_strain = yield_stress / E_mod   # Strain at yield

print(f"Yield Strain = {yield_strain:.6f}")

# ============================================================
# Generate Strain Range
# ============================================================
# Include strain from 0 to 1.0 with fine resolution
epsilon = np.linspace(0, 1.0, 2000)

# ============================================================
# Rate Term (constant for fixed strain rate)
# ============================================================
rate_term = 1 + C * np.log(strain_rate / ref_strain_rate)

# ============================================================
# Calculate True Stress
# ============================================================
# Initialize stress array
sigma = np.zeros_like(epsilon)

# Elastic region: σ = E * ε (for ε < yield_strain)
elastic_region = epsilon < yield_strain
sigma[elastic_region] = E_mod * epsilon[elastic_region]

# Plastic region: σ = (A + B * ε^n) * rate_term (for ε >= yield_strain)
plastic_region = epsilon >= yield_strain
sigma[plastic_region] = (A + B * (epsilon[plastic_region] ** n)) * rate_term

# ============================================================
# Create Output Directory
# ============================================================
output_dir = 'output_plots'
os.makedirs(output_dir, exist_ok=True)

# ============================================================
# PLOT 1: Johnson-Cook True Stress vs. True Strain
# ============================================================
fig, ax = plt.subplots(figsize=(10, 6))

# Plot the curve
ax.plot(epsilon, sigma / 1e6, 'b-', linewidth=2.5, 
        label=f'Johnson-Cook (ε̇ = {strain_rate} s⁻¹)')

# Formatting
ax.set_xlabel('True Strain', fontsize=14)
ax.set_ylabel('True Stress (MPa)', fontsize=14)
ax.set_title('True Stress vs. True Strain for 6061 Aluminum (Johnson-Cook)', fontsize=16)

# Set axis limits
ax.set_xlim(0, 1.0)
ax.set_ylim(0, 500)

# Set y-axis ticks at 100 MPa intervals
ax.set_yticks(np.arange(0, 501, 100))
ax.set_yticklabels([f'{int(x)}' for x in np.arange(0, 501, 100)])

# Add grid
ax.grid(True, alpha=0.3, linestyle='--')

# Add legend
ax.legend(loc='best', fontsize=12)

# Add annotations
ax.text(0.05, 0.95, f'A = {A/1e6:.0f} MPa', transform=ax.transAxes, fontsize=11)
ax.text(0.05, 0.90, f'B = {B/1e6:.0f} MPa', transform=ax.transAxes, fontsize=11)
ax.text(0.05, 0.85, f'n = {n}', transform=ax.transAxes, fontsize=11)
ax.text(0.05, 0.80, f'ε̇ = {strain_rate} s⁻¹', transform=ax.transAxes, fontsize=11)

# Mark yield point
ax.plot(yield_strain, yield_stress / 1e6, 'ro', markersize=8, label='Yield Point')
ax.annotate(f'Yield: {A/1e6:.0f} MPa', 
            xy=(yield_strain, yield_stress / 1e6),
            xytext=(yield_strain + 0.05, yield_stress / 1e6 + 50),
            fontsize=10,
            arrowprops=dict(arrowstyle='->', color='red'))

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'true_stress_strain_johnson_cook.png'), 
            dpi=300, bbox_inches='tight')
plt.close()

# ============================================================
# PLOT 2: Comparison with Paper's Power-Law Model (No Experimental Data)
# ============================================================
# Paper's power-law parameters (from paper Fig. 5)
Y_paper = 262e6      # 262 MPa -> Pa
n_paper = 0.085
E_paper = 69e9       # 69 GPa -> Pa
yield_strain_paper = Y_paper / E_paper

# Paper's power-law stress
sigma_paper = np.zeros_like(epsilon)
elastic_paper = epsilon < yield_strain_paper
sigma_paper[elastic_paper] = E_paper * epsilon[elastic_paper]
plastic_paper = epsilon >= yield_strain_paper
sigma_paper[plastic_paper] = Y_paper * ((E_paper * epsilon[plastic_paper]) / Y_paper) ** n_paper

# Create comparison plot
fig, ax = plt.subplots(figsize=(12, 8))

# Johnson-Cook curve
ax.plot(epsilon, sigma / 1e6, 'b-', linewidth=2.5, 
        label='Johnson-Cook (Lesuer 2001)')

# Power-law curve (paper's model)
ax.plot(epsilon, sigma_paper / 1e6, 'r--', linewidth=2.5, 
        label=f'Power-Law (Paper Eq. 1b, n={n_paper})')

# Formatting
ax.set_xlabel('True Strain', fontsize=14)
ax.set_ylabel('True Stress (MPa)', fontsize=14)
ax.set_title('Comparison: Johnson-Cook vs. Power-Law Models', fontsize=16)

# Set axis limits
ax.set_xlim(0, 1.0)
ax.set_ylim(0, 500)

# Set y-axis ticks at 100 MPa intervals
ax.set_yticks(np.arange(0, 501, 100))
ax.set_yticklabels([f'{int(x)}' for x in np.arange(0, 501, 100)])

# Add grid
ax.grid(True, alpha=0.3, linestyle='--')

# Add legend
ax.legend(loc='best', fontsize=11)

# Add annotations with model parameters
ax.text(0.05, 0.95, f'Johnson-Cook: A={A/1e6:.0f}, B={B/1e6:.0f}, n={n}',
        transform=ax.transAxes, fontsize=10, verticalalignment='top',
        bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
ax.text(0.05, 0.88, f'Power-Law: Y={Y_paper/1e6:.0f} MPa, n={n_paper}',
        transform=ax.transAxes, fontsize=10, verticalalignment='top',
        bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))

# Mark yield points
ax.plot(yield_strain, yield_stress / 1e6, 'bo', markersize=6, label='JC Yield')
ax.plot(yield_strain_paper, Y_paper / 1e6, 'ro', markersize=6, label='Power-Law Yield')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'comparison_johnson_cook_power_law.png'), 
            dpi=300, bbox_inches='tight')
plt.close()

# ============================================================
# PLOT 3: Stress vs. Strain Rate (Rate Sensitivity)
# ============================================================
strain_rates = np.logspace(-4, 4, 50)  # 10^-4 to 10^4 s^-1
epsilon_fixed = 0.5  # Fixed strain for comparison

# Calculate stress at fixed strain for different strain rates
stress_vs_rate = (A + B * (epsilon_fixed ** n)) * (1 + C * np.log(strain_rates / ref_strain_rate))

fig, ax = plt.subplots(figsize=(10, 6))

ax.semilogx(strain_rates, stress_vs_rate / 1e6, 'b-', linewidth=2.5)
ax.plot([strain_rate], [(A + B * (epsilon_fixed ** n)) * rate_term / 1e6], 'ro', 
        markersize=8, label=f'ε̇ = {strain_rate} s⁻¹ (Paper Fig. 5)')

ax.set_xlabel('Strain Rate (s⁻¹)', fontsize=14)
ax.set_ylabel('True Stress (MPa)', fontsize=14)
ax.set_title(f'Flow Stress vs. Strain Rate at ε = {epsilon_fixed}', fontsize=16)
ax.grid(True, alpha=0.3, linestyle='--', which='both')
ax.legend(fontsize=12)
ax.set_xlim(1e-4, 1e4)

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'stress_vs_strain_rate.png'), 
            dpi=300, bbox_inches='tight')
plt.close()

# ============================================================
# Print Results
# ============================================================
print("\n" + "="*70)
print("TRUE STRESS vs. TRUE STRAIN RESULTS (Johnson-Cook Model)")
print("="*70)

print(f"\nJohnson-Cook Parameters:")
print(f"  A = {A/1e6:.0f} MPa (Yield Stress)")
print(f"  B = {B/1e6:.0f} MPa (Hardening Constant)")
print(f"  n = {n} (Hardening Exponent)")
print(f"  C = {C} (Strain Rate Sensitivity)")
print(f"  Strain Rate = {strain_rate} s⁻¹")
print(f"  Reference Strain Rate = {ref_strain_rate} s⁻¹")
print(f"  Rate Term = {rate_term:.6f}")

print(f"\nSample Calculation at ε = 0.50:")
print(f"  ε^0.42 = {0.50**0.42:.4f}")
print(f"  Hardening Term = (A + B*ε^n) = {(A + B * (0.50**0.42))/1e6:.2f} MPa")
print(f"  Rate Term = {rate_term:.6f}")
print(f"  True Stress = {(A + B * (0.50**0.42)) * rate_term / 1e6:.2f} MPa")

print(f"\nStress at Key Strain Values:")
print("-"*50)
print(f"  {'Strain':<10} {'True Stress (MPa)':<20}")
print("-"*50)
for eps_val in [0.0, 0.05, 0.10, 0.20, 0.30, 0.40, 0.50, 0.60, 0.70, 0.80, 0.90, 1.0]:
    if eps_val == 0.0:
        stress = A * rate_term
    elif eps_val < yield_strain:
        stress = E_mod * eps_val
    else:
        stress = (A + B * (eps_val ** n)) * rate_term
    print(f"  {eps_val:<10.2f} {stress/1e6:<20.2f}")

print("\n" + "="*70)
print(f"Plots saved to: {output_dir}/")
print("  - true_stress_strain_johnson_cook.png")
print("  - comparison_johnson_cook_power_law.png")
print("  - stress_vs_strain_rate.png")
print("="*70)