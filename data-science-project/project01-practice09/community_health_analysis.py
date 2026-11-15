import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

os.makedirs("visualizations", exist_ok=True)

df_raw = pd.read_csv("export.csv")

target_measures = [
    "Housing insecurity in the past 12 months among adults",
    "Depression among adults"
]

df_filter = df_raw[df_raw["Measure"].isin(target_measures)].copy()

df_pivot = df_filter.pivot_table(
    index=["StateDesc", "LocationName"],
    columns="Measure",
    values="Data_Value",
    aggfunc="first"
).reset_index()

print("All column names after pivoting:")
print(df_pivot.columns.tolist())

df_pivot.columns = ["StateName", "CountyName", "HousingInsecurity", "Depression"]
df_clean = df_pivot.dropna()

print(f"\nNumber of valid county records after cleaning: {len(df_clean)}")
corr_val = df_clean["HousingInsecurity"].corr(df_clean["Depression"])
print(f"Correlation between Housing Insecurity and Depression Prevalence: {corr_val:.3f}")

# ========== Figure 1: Correlation Heatmap ==========
plt.figure(figsize=(6,5))
corr_matrix = df_clean[["HousingInsecurity", "Depression"]].corr()
sns.heatmap(corr_matrix, annot=True, cmap="RdYlBu_r", fmt=".2f")
plt.title("Correlation: Housing Insecurity vs Adult Depression")
plt.tight_layout()
plt.savefig("visualizations/correlation_heatmap.png", dpi=300)
plt.close()

# ========== Figure 2: Top 10 States Bar Chart for Depression Prevalence ==========
state_data = df_clean.groupby("StateName")["Depression"].mean().sort_values(ascending=False).head(10)
plt.figure(figsize=(10,5))
state_data.plot(kind="bar", color="#c84248")
plt.title("Top 10 US States: Average Adult Depression Prevalence")
plt.ylabel("Prevalence (%)")
plt.xlabel("State")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("visualizations/state_bar.png", dpi=300)
plt.close()

print("\n✅ Both figures successfully saved to the visualizations folder!")