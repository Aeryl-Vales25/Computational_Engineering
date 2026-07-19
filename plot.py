import matplotlib.pyplot as plt # type: ignore


# Small sample data

months = [
    "Jan", "Feb", "Mar", "Apr",
    "May", "Jun", "Jul", "Aug"
]

deaths = [
    8000, 8200, 8500, 8700,
    9000, 9200, 9500, 9800
]


# Plot data

plt.figure(figsize=(8,4))

plt.plot(
    months,
    deaths,
    marker="o",
    label="Accidental Deaths"
)


plt.xlabel("Month")
plt.ylabel("Number of Deaths")

plt.title(
    "Monthly Accidental Deaths"
)


plt.legend()
plt.grid()

# Save the plot instead of showing it
plt.savefig('accidental_deaths.png', dpi=300, bbox_inches='tight')
print("✅ Plot saved as 'accidental_deaths.png'")