import pandas as pd
import matplotlib.pyplot as plt

rate = "Estimated Unemployment Rate (%)"

def load(name):
    df = pd.read_csv(name)
    df.columns = df.columns.str.strip()
    df = df.dropna()
    df["Date"] = pd.to_datetime(df["Date"].str.strip(), format="%d-%m-%Y")
    return df

# both files
india = load("IN_INDIA.csv")
year2020 = load("UNEMPLOYMENT.csv")

# IN_INDIA.csv: trend over time
trend = india.groupby("Date")[rate].mean()
trend.plot(marker="o", figsize=(10, 5), title="Unemployment rate in India")
plt.ylabel(rate)
plt.tight_layout()
plt.show()

# IN_INDIA.csv: before and during Covid
before = india[india["Date"] < "2020-03-25"][rate].mean()
after = india[india["Date"] >= "2020-03-25"][rate].mean()
print("Average before Covid:", round(before, 2))
print("Average during Covid:", round(after, 2))

# IN_INDIA.csv: rural and urban
area = india.groupby(["Date", "Area"])[rate].mean().unstack()
area.plot(marker="o", figsize=(10, 5), title="Rural vs Urban")
plt.ylabel(rate)
plt.tight_layout()
plt.show()

# UNEMPLOYMENT.csv: states in 2020
states = year2020.groupby("Region")[rate].mean().sort_values(ascending=False)
states.plot(kind="bar", figsize=(12, 5), title="Average unemployment by state (2020)")
plt.ylabel(rate)
plt.tight_layout()
plt.show()

print("\nTop 5 states:")
print(states.head().round(2))