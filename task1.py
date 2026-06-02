import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("population_by_age_group.csv")

# Select Afghanistan (first row)
country = df.iloc[0]

# Age groups
age_groups = [
    '0-4 years',
    '5-14 years',
    '15-24 years',
    '25-64 years',
    '65+'
]

# Population values
population = [
    country['0-4 years'],
    country['5-14 years'],
    country['15-24 years'],
    country['25-64 years'],
    country['65+']
]

# Create bar chart
plt.figure(figsize=(10, 6))

bars = plt.bar(age_groups, population)

plt.title(f"Population Distribution by Age Group - {country['Country']}")
plt.xlabel("Age Groups")
plt.ylabel("Population")

# Add values on bars
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height,
        f"{int(height):,}",
        ha='center',
        va='bottom'
    )

plt.tight_layout()

# Save chart
plt.savefig("population_distribution.png")

# Show chart
plt.show()