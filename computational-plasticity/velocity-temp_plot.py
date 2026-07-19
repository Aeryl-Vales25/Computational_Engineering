import matplotlib
matplotlib.use('Agg')  # For headless environments

import numpy as np
import matplotlib.pyplot as plt
import os

# ============================================================
# Data: Striking Velocity vs. NT11 Temperature
# ============================================================
striking_velocities = np.array([508, 630, 730, 863])
nt11_temperatures = np.array([810, 784, 618, 583])  # °C

# ============================================================
# Create Output Directory
# ============================================================
output_dir = 'output_plots'
os.makedirs(output_dir, exist_ok=True)

# ============================================================
# PLOT: Striking Velocity vs. NT11 Temperature
# ============================================================
fig, ax = plt.subplots(figsize=(10, 6))

# Plot the data points with markers and line
ax.plot(striking_velocities, nt11_temperatures, 'ro-', linewidth=2.5, markersize=10,
        markerfacecolor='red', markeredgecolor='darkred',
        label='NT11 Temperature')

# Formatting
ax.set_xlabel('Striking Velocity, V$_s$ (m/s)', fontsize=14)
ax.set_ylabel('NT11 Temperature (°C)', fontsize=14)
ax.set_title('Striking Velocity vs. NT11 Temperature', fontsize=16)

# Set axis limits
ax.set_xlim(480, 900)
ax.set_ylim(500, 850)

# Set x-axis ticks at the exact striking velocities
ax.set_xticks(striking_velocities)
ax.set_xticklabels([f'{int(v)}' for v in striking_velocities])

# Set y-axis ticks
ax.set_yticks(np.arange(500, 851, 50))

# Add grid
ax.grid(True, alpha=0.3, linestyle='--')

# Add legend
ax.legend(loc='best', fontsize=12)

# ============================================================
# Add Annotations for Each Data Point
# ============================================================
for i, (vs, temp) in enumerate(zip(striking_velocities, nt11_temperatures)):
    ax.annotate(f'{temp}°C', 
                xy=(vs, temp),
                xytext=(vs + 10, temp + 10),
                fontsize=10,
                color='red',
                bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='red', alpha=0.7))

# ============================================================
# Add a note about the pattern
# ============================================================
ax.text(0.95, 0.05, 'Pattern: Temperature decreases\nas velocity increases',
        transform=ax.transAxes,
        fontsize=11,
        verticalalignment='bottom',
        horizontalalignment='right',
        bbox=dict(boxstyle='round', facecolor='white', edgecolor='black', alpha=0.8))

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'striking_velocity_vs_nt11.png'), 
            dpi=300, bbox_inches='tight')
plt.close()

# ============================================================
# Print Results
# ============================================================
print("\n" + "="*60)
print("STRIKING VELOCITY vs. NT11 TEMPERATURE")
print("="*60)

print("\nData:")
print("-"*40)
print(f"  {'Vs (m/s)':<12} {'NT11 (°C)':<12}")
print("-"*40)
for vs, temp in zip(striking_velocities, nt11_temperatures):
    print(f"  {vs:<12} {temp:<12}")
print("-"*40)

print(f"\nPattern: Temperature DECREASES as striking velocity INCREASES")
print(f"  Reason: Higher velocity = shorter interaction time = less heat accumulation")

print("\n" + "="*60)
print(f"Plot saved to: {output_dir}/striking_velocity_vs_nt11.png")
print("="*60)