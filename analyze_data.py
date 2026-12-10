import pandas as pd

data = pd.read_csv("data/cleaned/world_bank_integrated.csv")

indicators = ["GDP", "ElectricityAccess", "LifeExpectancy"]
complete = data.dropna(subset=indicators)
coverage = complete.groupby("Year").size()

print("Total rows:", len(data))
print("Complete rows:", len(complete))
print("Complete rows by year (last 5 years):")
print(coverage.tail())

import json
from urllib.request import urlopen

url = "https://api.worldbank.org/v2/country?format=json&per_page=400"

with urlopen(url, timeout=30) as response:
    _, entities = json.load(response)

region_by_code = {
    entity["id"]: entity["region"]["value"].strip()
    for entity in entities
}

data["World Bank Region"] = data["Country Code"].map(region_by_code)

unmatched = data.loc[data["World Bank Region"].isna(), "Country Code"].unique()
print("Unmatched codes:", unmatched.tolist())

economies = data.loc[
    data["World Bank Region"].notna()
    & data["World Bank Region"].ne("Aggregates")
]

sample_2024 = economies.loc[economies["Year"].eq(2024)].dropna(subset=indicators)

print("Individual economies in dataset:", economies["Country Code"].nunique())
print("Complete individual economies in 2024:", len(sample_2024))

correlations = sample_2024[indicators].rank().corr()
print("\n2024 Spearman correlations:")
print(correlations.round(3))

from pathlib import Path

import matplotlib.pyplot as plt

Path("results").mkdir(exist_ok=True)

fig, ax = plt.subplots()
ax.scatter(sample_2024["GDP"], sample_2024["LifeExpectancy"], alpha=0.6)
ax.set_xscale("log")
ax.set_xlabel("Total GDP (current US$, log scale)")
ax.set_ylabel("Life expectancy at birth (years)")
ax.set_title("GDP and Life Expectancy in 2024")

fig.tight_layout()
fig.savefig("results/gdp_vs_life_expectancy.png", dpi=150)
plt.close(fig)

# Plot 2: GDP vs. electricity access
fig, ax = plt.subplots()
ax.scatter(sample_2024["GDP"], sample_2024["ElectricityAccess"], alpha=0.6)
ax.set_xscale("log")
ax.set_xlabel("Total GDP (current US$, log scale)")
ax.set_ylabel("Access to electricity (% of population)")
ax.set_title("GDP and Electricity Access in 2024")

fig.tight_layout()
fig.savefig("results/gdp_vs_electricity_access.png", dpi=150)
plt.close(fig)

# Plot 3: Electricity access vs. life expectancy
fig, ax = plt.subplots()
ax.scatter(
    sample_2024["ElectricityAccess"],
    sample_2024["LifeExpectancy"],
    alpha=0.6,
)
ax.set_xlabel("Access to electricity (% of population)")
ax.set_ylabel("Life expectancy at birth (years)")
ax.set_title("Electricity Access and Life Expectancy in 2024")

fig.tight_layout()
fig.savefig("results/electricity_access_vs_life_expectancy.png", dpi=150)
plt.close(fig)
