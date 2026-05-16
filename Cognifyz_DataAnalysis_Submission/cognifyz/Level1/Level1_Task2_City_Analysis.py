"""
Cognifyz Technologies - Data Analysis Internship
Level 1 | Task 2: City Analysis
- City with highest number of restaurants
- Average rating per city
- City with highest average rating
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

df = pd.read_csv("Dataset_.csv")

# ── City restaurant counts ─────────────────────────────────────────────────────
city_counts = df["City"].value_counts()
top_city_count = city_counts.idxmax()

# ── Average rating per city ────────────────────────────────────────────────────
city_avg_rating = df.groupby("City")["Aggregate rating"].mean().round(2)

# Filter cities with ≥10 restaurants for meaningful average
city_valid = city_counts[city_counts >= 10].index
city_avg_filtered = city_avg_rating[city_valid]

top_city_rating = city_avg_filtered.idxmax()

# ── Print Results ──────────────────────────────────────────────────────────────
print("=" * 60)
print("  COGNIFYZ | Level 1 Task 2 – City Analysis")
print("=" * 60)
print(f"\nCity with MOST restaurants : {top_city_count}  ({city_counts[top_city_count]} restaurants)")
print(f"City with HIGHEST avg rating: {top_city_rating}  (avg = {city_avg_filtered[top_city_rating]})")

print("\nTop 10 Cities by Restaurant Count:")
print(city_counts.head(10).to_string())

print("\nTop 10 Cities by Average Rating (min 10 restaurants):")
print(city_avg_filtered.sort_values(ascending=False).head(10).to_string())

# ── Visualisation ──────────────────────────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(16, 7))
fig.suptitle("City Analysis", fontsize=16, fontweight="bold")

# Top 10 cities by count
top10 = city_counts.head(10)
colors_count = ["#e74c3c" if c == top_city_count else "#3498db" for c in top10.index]
bars = axes[0].barh(top10.index[::-1], top10.values[::-1], color=colors_count[::-1], edgecolor="white")
axes[0].set_title("Top 10 Cities by Restaurant Count", fontsize=13)
axes[0].set_xlabel("Number of Restaurants")
for bar, val in zip(bars, top10.values[::-1]):
    axes[0].text(bar.get_width() + 5, bar.get_y() + bar.get_height()/2,
                 str(val), va="center", fontsize=9, fontweight="bold")
red_patch = mpatches.Patch(color="#e74c3c", label=f"Highest: {top_city_count}")
blue_patch = mpatches.Patch(color="#3498db", label="Other cities")
axes[0].legend(handles=[red_patch, blue_patch], fontsize=9)

# Top 10 cities by average rating
top10_rating = city_avg_filtered.sort_values(ascending=False).head(10)
colors_rating = ["#2ecc71" if c == top_city_rating else "#95a5a6" for c in top10_rating.index]
bars2 = axes[1].barh(top10_rating.index[::-1], top10_rating.values[::-1], color=colors_rating[::-1], edgecolor="white")
axes[1].set_title("Top 10 Cities by Avg Rating\n(cities with ≥10 restaurants)", fontsize=13)
axes[1].set_xlabel("Average Rating")
axes[1].set_xlim(0, 5.5)
for bar, val in zip(bars2, top10_rating.values[::-1]):
    axes[1].text(bar.get_width() + 0.03, bar.get_y() + bar.get_height()/2,
                 f"{val:.2f}", va="center", fontsize=9, fontweight="bold")
green_patch = mpatches.Patch(color="#2ecc71", label=f"Highest avg: {top_city_rating}")
grey_patch = mpatches.Patch(color="#95a5a6", label="Other cities")
plt.tight_layout()

plt.savefig("Level1_Task2_City_Analysis.png", dpi=150, bbox_inches="tight")
print("\n[Saved] Level1_Task2_City_Analysis.png")
plt.close()

# ── Save Summary CSV ───────────────────────────────────────────────────────────
summary = pd.DataFrame({
    "City": city_counts.index,
    "Restaurant Count": city_counts.values,
    "Average Rating": city_avg_rating.reindex(city_counts.index).values
})
summary.to_csv("Level1_Task2_City_Analysis_Summary.csv", index=False)
print("[Saved] Level1_Task2_City_Analysis_Summary.csv")
