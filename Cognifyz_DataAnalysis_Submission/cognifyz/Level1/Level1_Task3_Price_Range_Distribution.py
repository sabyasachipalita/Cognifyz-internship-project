"""
Cognifyz Technologies - Data Analysis Internship
Level 1 | Task 3: Price Range Distribution
- Histogram/bar chart of price range distribution
- Percentage of restaurants in each price range
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

df = pd.read_csv("Dataset_.csv")
total = len(df)

price_counts = df["Price range"].value_counts().sort_index()
price_pct = (price_counts / total * 100).round(2)
price_labels = {1: "Budget (1)", 2: "Affordable (2)", 3: "Mid-range (3)", 4: "Premium (4)"}

print("=" * 55)
print("  COGNIFYZ | Level 1 Task 3 – Price Range Distribution")
print("=" * 55)
print(f"\nTotal Restaurants: {total}\n")
print(f"{'Price Range':<20}{'Count':<10}{'Percentage'}")
print("-" * 45)
for pr in price_counts.index:
    label = price_labels.get(pr, str(pr))
    print(f"{label:<20}{price_counts[pr]:<10}{price_pct[pr]}%")

# ── Visualisation ──────────────────────────────────────────────────────────────
colors = ["#3498db", "#2ecc71", "#f39c12", "#e74c3c"]
labels = [price_labels.get(i, str(i)) for i in price_counts.index]

fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle("Price Range Distribution of Restaurants", fontsize=15, fontweight="bold")

# Bar chart
bars = axes[0].bar(labels, price_counts.values, color=colors, edgecolor="white", linewidth=1.5, width=0.6)
axes[0].set_title("Number of Restaurants per Price Range", fontsize=12)
axes[0].set_xlabel("Price Range Category")
axes[0].set_ylabel("Number of Restaurants")
for bar, val, pct in zip(bars, price_counts.values, price_pct.values):
    axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 15,
                 f"{val}\n({pct}%)", ha="center", va="bottom", fontsize=9, fontweight="bold")
axes[0].set_ylim(0, price_counts.max() * 1.18)
axes[0].tick_params(axis="x", labelsize=9)

# Pie chart
wedges, texts, autotexts = axes[1].pie(
    price_pct.values,
    labels=labels,
    autopct="%1.1f%%",
    colors=colors,
    startangle=90,
    wedgeprops=dict(edgecolor="white", linewidth=2),
    pctdistance=0.75
)
axes[1].set_title("Percentage Share per Price Range", fontsize=12)
for at in autotexts:
    at.set_fontsize(11)
    at.set_fontweight("bold")

plt.tight_layout()
plt.savefig("Level1_Task3_Price_Range_Distribution.png", dpi=150, bbox_inches="tight")
print("\n[Saved] Level1_Task3_Price_Range_Distribution.png")
plt.close()

# ── Save Summary CSV ───────────────────────────────────────────────────────────
summary = pd.DataFrame({
    "Price Range": price_counts.index,
    "Label": [price_labels.get(i, str(i)) for i in price_counts.index],
    "Restaurant Count": price_counts.values,
    "Percentage (%)": price_pct.values
})
summary.to_csv("Level1_Task3_Price_Range_Summary.csv", index=False)
print("[Saved] Level1_Task3_Price_Range_Summary.csv")
