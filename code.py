import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Data
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug']
deaths = [8000, 8200, 8500, 8700, 9000, 9200, 9500, 9800]

# Create bar chart
plt.figure(figsize=(10, 6))
plt.bar(months, deaths, color='skyblue', edgecolor='navy', linewidth=1.5)

# Labels and title
plt.xlabel('Month', fontsize=12)
plt.ylabel('Number of Deaths', fontsize=12)
plt.title('Monthly Accidental Deaths - Bar Chart', fontsize=14, fontweight='bold')

# Add value labels on top of bars
for i, v in enumerate(deaths):
    plt.text(i, v + 100, str(v), ha='center', va='bottom', fontsize=10)

plt.grid(axis='y', alpha=0.3)
plt.tight_layout()

# Save
plt.savefig('accidental_deaths_bar.png', dpi=300, bbox_inches='tight')
print("✅ Bar chart saved as 'accidental_deaths_bar.png'")