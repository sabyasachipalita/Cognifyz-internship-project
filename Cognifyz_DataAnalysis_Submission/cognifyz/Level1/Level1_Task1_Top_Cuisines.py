"""
Cognifyz Technologies - Data Analysis Internship
Level 1 | Task 1: Top Cuisines
- Determine the top 3 most common cuisines
- Calculate the percentage of restaurants that serve each top cuisine
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# ── Load Data ──────────────────────────────────────────────────────────────────
df = pd.read_csv("Dataset_.csv")
total = len(df)

# ── Process Cuisines ───────────────────────────────────────────────────────────
# Each row may list multiple cuisines separated by ", "
cuisine_series = df["Cuisines"].dropna().str.split(", ")
all_cuisines = [c.strip() for sublist in cuisine_series for c in sublist]
cuisine_counts = pd.Series(all_cuisines).value_counts()

top3 = cuisine_counts.head(3)
top3_pct = (top3 / total * 100).round(2)

# ── Print Results ──────────────────────────────────────────────────────────────
print("=" * 55)
print("  COGNIFYZ | Level 1 Task 1 – Top Cuisines")
print("=" * 55)
print(f"\nTotal Restaurants: {total}\n")
print(f"{'Rank':<6}{'Cuisine':<20}{'Count':<10}{'% of Restaurants'}")
print("-" * 55)
for rank, (cuisine, count) in enumerate(top3.items(), 1):
    pct = top3_pct[cuisine]
    print(f"{rank:<6}{cuisine:<20}{count:<10}{pct}%")

# ── Visualisation ──────────────────────────────────────────────────────────────
colors = ["#2ecc71", "#3498db", "#e74c3c"]
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle("Top 3 Most Common Cuisines", fontsize=16, fontweight="bold", y=1.02)

# Bar chart
bars = axes[0].bar(top3.index, top3.values, color=colors, edgecolor="white", linewidth=1.5)
axes[0].set_title("Restaurant Count per Top Cuisine", fontsize=13)
axes[0].set_xlabel("Cuisine", fontsize=11)
axes[0].set_ylabel("Number of Restaurants", fontsize=11)
for bar, val in zip(bars, top3.values):
    axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 10,
                 str(val), ha="center", va="bottom", fontweight="bold")
axes[0].set_ylim(0, top3.values.max() * 1.15)
axes[0].tick_params(axis="x", labelsize=10)

# Pie chart
wedges, texts, autotexts = axes[1].pie(
    top3_pct.values,
    labels=top3.index,
    autopct="%1.1f%%",
    colors=colors,
    startangle=140,
    wedgeprops=dict(edgecolor="white", linewidth=2)
)
axes[1].set_title("% of Restaurants Serving Each Cuisine\n(out of total restaurants)", fontsize=13)
for at in autotexts:
    at.set_fontsize(11)
    at.set_fontweight("bold")

plt.tight_layout()
plt.savefig("Level1_Task1_Top_Cuisines.png", dpi=150, bbox_inches="tight")
print("\n[Saved] Level1_Task1_Top_Cuisines.png")
plt.close()

# ── Save Summary CSV ───────────────────────────────────────────────────────────
summary = pd.DataFrame({
    "Rank": range(1, 4),
    "Cuisine": top3.index,
    "Restaurant Count": top3.values,
    "Percentage (%)": top3_pct.values
})
summary.to_csv("Level1_Task1_Top_Cuisines_Summary.csv", index=False)
print("[Saved] Level1_Task1_Top_Cuisines_Summary.csv")
