import matplotlib
matplotlib.use('Agg')  # For headless environments

import numpy as np
import matplotlib.pyplot as plt
import os

# ============================================================
# Analytical Model (Paper Eq. 3)
# V_r = V_bl * sqrt((V_s / V_bl)^2 - 1)
# ============================================================
V_bl = 307  # Ballistic limit velocity from paper (m/s)

# Generate the model curve
Vs_model = np.linspace(V_bl, 900, 500)
Vr_model = V_bl * np.sqrt((Vs_model / V_bl)**2 - 1)

# ============================================================
# YOUR DATA: Striking Velocities and Results
# ============================================================
# Striking velocities you used
Vs_abq = np.array([508, 565, 630, 730, 863])

# Your Abaqus residual velocities
Vr_abq = np.array([427.7, 493, 567, 677, 819])

# Paper's experimental residual velocities (from Fig. 7)
Vr_paper = np.array([415, 482, 555, 665, 802])

# ============================================================
# Calculate Errors
# ============================================================
errors = Vr_abq - Vr_paper
error_percent = (errors / Vr_paper) * 100

# ============================================================
# Create Output Directory
# ============================================================
output_dir = 'output_plots'
os.makedirs(output_dir, exist_ok=True)

# ============================================================
# PLOT: Residual Velocity vs. Striking Velocity (Figure 7)
# ============================================================
fig, ax = plt.subplots(figsize=(12, 8))

# 1. Analytical model prediction (solid line)
ax.plot(Vs_model, Vr_model, 'b-', linewidth=2.5, 
        label='Analytical Model (Paper Eq. 3)')

# 2. Paper's experimental data points (black circles)
ax.plot(Vs_abq, Vr_paper, 'ko', markersize=10, 
        label='Experimental Data (Paper Fig. 7)')

# 3. Abaqus simulation results (red squares)
ax.plot(Vs_abq, Vr_abq, 'rs', markersize=12, 
        markerfacecolor='red', markeredgecolor='darkred',
        label='Abaqus Simulation Results')

# 4. Ballistic limit point
ax.plot(V_bl, 0, 'b^', markersize=14, 
        label=f'Ballistic Limit (V$_bl$ = {V_bl} m/s)')

# Formatting
ax.set_xlabel('Striking Velocity, V$_s$ (m/s)', fontsize=14)
ax.set_ylabel('Residual Velocity, V$_r$ (m/s)', fontsize=14)
ax.set_title('Residual Velocity vs. Striking Velocity for Normal Impact', fontsize=16)

# Set axis limits
ax.set_xlim(250, 900)
ax.set_ylim(-20, 850)

# Add grid
ax.grid(True, alpha=0.3, linestyle='--')

# Add legend
ax.legend(loc='upper left', fontsize=12)

# ============================================================
# Add Model Equation
# ============================================================
ax.text(0.55, 0.95, 'Model: V$_r$ = V$_bl$ * sqrt((V$_s$/V$_bl$)$^2$ - 1)',
        transform=ax.transAxes,
        fontsize=12,
        verticalalignment='top',
        horizontalalignment='center',
        bbox=dict(boxstyle='round', facecolor='white', edgecolor='blue', alpha=0.9))

# ============================================================
# Add Annotations for Abaqus Results
# ============================================================
for i, (vs, vr) in enumerate(zip(Vs_abq, Vr_abq)):
    ax.annotate(f'({vs}, {vr:.1f})', 
                xy=(vs, vr),
                xytext=(vs + 10, vr + 20),
                fontsize=9,
                color='red',
                bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='red', alpha=0.7))

# ============================================================
# Add Annotations for Ballistic Limit
# ============================================================
ax.annotate(f'V$_bl$ = {V_bl} m/s', 
            xy=(V_bl, 0),
            xytext=(V_bl + 30, 30),
            fontsize=11,
            color='blue',
            fontweight='bold',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='blue', alpha=0.7),
            arrowprops=dict(arrowstyle='->', color='blue'))

# ============================================================
# Add Text Box with Data Table (Error column removed)
# ============================================================
table_text = (
    "Abaqus Simulation Results:\n"
    "--------------------------------------------------\n"
    "Vs (m/s) | Vr (Paper) | Vr (Abaqus) | Error (%)\n"
    "--------------------------------------------------\n"
    f"  {Vs_abq[0]:<8} |   {Vr_paper[0]:<9} |    {Vr_abq[0]:<10.1f} |   {error_percent[0]:+6.2f}%\n"
    f"  {Vs_abq[1]:<8} |   {Vr_paper[1]:<9} |    {Vr_abq[1]:<10.1f} |   {error_percent[1]:+6.2f}%\n"
    f"  {Vs_abq[2]:<8} |   {Vr_paper[2]:<9} |    {Vr_abq[2]:<10.1f} |   {error_percent[2]:+6.2f}%\n"
    f"  {Vs_abq[3]:<8} |   {Vr_paper[3]:<9} |    {Vr_abq[3]:<10.1f} |   {error_percent[3]:+6.2f}%\n"
    f"  {Vs_abq[4]:<8} |   {Vr_paper[4]:<9} |    {Vr_abq[4]:<10.1f} |   {error_percent[4]:+6.2f}%\n"
    "--------------------------------------------------\n"
    f"Mean Absolute Error: {np.mean(np.abs(error_percent)):.2f}%\n"
    "Conclusion: Good Agreement!"
)

ax.text(0.60, 0.05, table_text,
        transform=ax.transAxes,
        fontsize=9,
        verticalalignment='bottom',
        bbox=dict(boxstyle='round', facecolor='white', edgecolor='black', alpha=0.9),
        family='monospace')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'residual_velocity_fig7.png'), 
            dpi=300, bbox_inches='tight')
plt.close()

# ============================================================
# Print Detailed Results
# ============================================================
print("\n" + "="*70)
print("RESIDUAL VELOCITY vs. STRIKING VELOCITY (Normal Impact)")
print("="*70)

print(f"\nBallistic Limit Velocity:")
print(f"  V_bl = {V_bl} m/s (from paper)")

print(f"\nAnalytical Model: V_r = V_bl * sqrt((V_s / V_bl)^2 - 1)")

print("\nAbaqus Simulation Results vs. Experimental Data:")
print("-"*70)
print(f"  {'Vs (m/s)':<12} {'Vr (Paper)':<15} {'Vr (Abaqus)':<15} {'Error (%)':<10}")
print("-"*70)
for vs, vr_paper, vr_abq, err_pct in zip(Vs_abq, Vr_paper, Vr_abq, error_percent):
    print(f"  {vs:<12} {vr_paper:<15} {vr_abq:<15.1f} {err_pct:+9.2f}%")
print("-"*70)

print(f"\nMean Absolute Percentage Error: {np.mean(np.abs(error_percent)):.2f}%")

print("\nConclusion:")
print("  The Abaqus simulation results show good agreement with the")
print("  experimental results from the paper, with a mean absolute")
print(f"  percentage error of {np.mean(np.abs(error_percent)):.2f}%.")

print("\n" + "="*70)
print(f"Plot saved to: {output_dir}/residual_velocity_fig7.png")
print("="*70)

# ============================================================
# Verification: Abaqus results vs. Model Prediction
# ============================================================
print("\nVerification: Abaqus results vs. Model Prediction")
print("-"*60)
for vs, vr_abq in zip(Vs_abq, Vr_abq):
    vr_model = V_bl * np.sqrt((vs / V_bl)**2 - 1)
    diff = vr_abq - vr_model
    diff_pct = (diff / vr_model) * 100
    print(f"  Vs = {vs} m/s: Model Vr = {vr_model:.1f} m/s, Abaqus Vr = {vr_abq:.1f} m/s, Difference = {diff:+.1f} m/s ({diff_pct:+.2f}%)")
print("-"*60)