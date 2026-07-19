import matplotlib
matplotlib.use('Agg')  # For headless environments

import numpy as np
import matplotlib.pyplot as plt
import os

# ============================================================
# Data: Striking Velocity vs. Von Mises Stress
# ============================================================
striking_velocities = np.array([508, 565, 630, 730, 863])
von_mises_stress = np.array([450, 440, 456, 459, 448])  # MPa

# Johnson-Cook yield stress for comparison
A = 324  # MPa (yield stress from JC model)

# ============================================================
# Create Output Directory
# ============================================================
output_dir = 'output_plots'
os.makedirs(output_dir, exist_ok=True)

# ============================================================
# PLOT: Striking Velocity vs. Von Mises Stress
# ============================================================
fig, ax = plt.subplots(figsize=(10, 6))

# Plot the data points with markers and line
ax.plot(striking_velocities, von_mises_stress, 'bo-', linewidth=2.5, markersize=10,
        markerfacecolor='blue', markeredgecolor='darkblue',
        label='Von Mises Stress (Peak)')

# Add a horizontal line for yield stress
ax.axhline(y=A, color='r', linestyle='--', linewidth=2.5, 
           label=f'Yield Stress (A = {A} MPa)')

# Formatting
ax.set_xlabel('Striking Velocity, V$_s$ (m/s)', fontsize=14)
ax.set_ylabel('Von Mises Stress (MPa)', fontsize=14)
ax.set_title('Striking Velocity vs. Peak Von Mises Stress', fontsize=16)

# Set axis limits - START FROM 300 MPa TO SHOW YIELD STRESS LINE
ax.set_xlim(480, 900)
ax.set_ylim(300, 500)

# Set x-axis ticks at the exact striking velocities
ax.set_xticks(striking_velocities)
ax.set_xticklabels([f'{int(v)}' for v in striking_velocities])

# Set y-axis ticks
ax.set_yticks(np.arange(300, 501, 25))

# Add grid
ax.grid(True, alpha=0.3, linestyle='--')

# Add legend
ax.legend(loc='best', fontsize=12)

# ============================================================
# Add Annotations for Each Data Point
# ============================================================
for i, (vs, stress) in enumerate(zip(striking_velocities, von_mises_stress)):
    ax.annotate(f'{stress} MPa', 
                xy=(vs, stress),
                xytext=(vs + 10, stress + 5),
                fontsize=10,
                color='blue',
                bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='blue', alpha=0.7))

# ============================================================
# Add annotation for yield stress
# ============================================================
ax.annotate(f'Yield Stress = {A} MPa', 
            xy=(500, A),
            xytext=(510, A + 15),
            fontsize=11,
            color='red',
            fontweight='bold',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='red', alpha=0.7))

# ============================================================
# Add a note about the pattern
# ============================================================
ax.text(0.95, 0.05, 'Pattern: Stress remains relatively constant\n(~440-460 MPa) across all velocities',
        transform=ax.transAxes,
        fontsize=11,
        verticalalignment='bottom',
        horizontalalignment='right',
        bbox=dict(boxstyle='round', facecolor='white', edgecolor='black', alpha=0.8))

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'striking_velocity_vs_von_mises.png'), 
            dpi=300, bbox_inches='tight')
plt.close()

# ============================================================
# Print Results
# ============================================================
print("\n" + "="*60)
print("STRIKING VELOCITY vs. VON MISES STRESS")
print("="*60)

print("\nData:")
print("-"*50)
print(f"  {'Vs (m/s)':<12} {'Von Mises (MPa)':<18}")
print("-"*50)
for vs, stress in zip(striking_velocities, von_mises_stress):
    print(f"  {vs:<12} {stress:<18}")
print("-"*50)

print(f"\nYield Stress (A) = {A} MPa")
print(f"All Von Mises stresses are ABOVE the yield stress ({A} MPa)")

print(f"\nAverage Von Mises Stress: {np.mean(von_mises_stress):.1f} MPa")
print(f"Standard Deviation: {np.std(von_mises_stress):.1f} MPa")
print(f"Range: {np.min(von_mises_stress)} - {np.max(von_mises_stress)} MPa")

print("\nPattern: Von Mises stress remains relatively constant (~440-460 MPa)")
print("  across all striking velocities.")

print("\n" + "="*60)
print(f"Plot saved to: {output_dir}/striking_velocity_vs_von_mises.png")
print("="*60)