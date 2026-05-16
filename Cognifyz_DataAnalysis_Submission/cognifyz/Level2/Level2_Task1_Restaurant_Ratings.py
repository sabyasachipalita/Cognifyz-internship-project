"""
Cognifyz Technologies - Data Analysis Internship
Level 2 | Task 1: Restaurant Ratings
- Distribution of aggregate ratings & most common rating range
- Average number of votes received by restaurants
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("Dataset_.csv")

# ── Rating distribution ────────────────────────────────────────────────────────
# Define bins: 0-1, 1-2, 2-3, 3-4, 4-5
bins   = [0, 1, 2, 3, 4, 5]
labels = ["0–1", "1–2", "2–3", "3–4", "4–5"]
df["Rating Range"] = pd.cut(df["Aggregate rating"], bins=bins, labels=labels, include_lowest=True)
rating_dist = df["Rating Range"].value_counts().sort_index()
most_common_range = rating_dist.idxmax()

avg_votes = df["Votes"].mean().round(2)
median_votes = df["Votes"].median()

print("=" * 55)
print("  COGNIFYZ | Level 2 Task 1 – Restaurant Ratings")
print("=" * 55)
print(f"\nRating Distribution:")
print(f"{'Range':<10}{'Count':<10}{'%'}")
print("-" * 30)
total = len(df)
for rng, cnt in rating_dist.items():
    print(f"{rng:<10}{cnt:<10}{round(cnt/total*100,2)}%")
print(f"\nMost Common Rating Range: {most_common_range}")
print(f"Average Votes per Restaurant: {avg_votes}")
print(f"Median Votes per Restaurant : {median_votes}")

# ── Visualisation ──────────────────────────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(15, 6))
fig.suptitle("Restaurant Ratings Analysis", fontsize=16, fontweight="bold")

# Rating distribution bar chart
colors = ["#e74c3c" if r == most_common_range else "#3498db" for r in rating_dist.index]
bars = axes[0].bar(rating_dist.index, rating_dist.values, color=colors, edgecolor="white", linewidth=1.5)
axes[0].set_title("Distribution of Aggregate Ratings", fontsize=13)
axes[0].set_xlabel("Rating Range")
axes[0].set_ylabel("Number of Restaurants")
for bar, val in zip(bars, rating_dist.values):
    axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 15,
                 str(val), ha="center", va="bottom", fontweight="bold")
axes[0].set_ylim(0, rating_dist.max() * 1.15)

import matplotlib.patches as mpatches
red_p = mpatches.Patch(color="#e74c3c", label=f"Most Common: {most_common_range}")
blue_p = mpatches.Patch(color="#3498db", label="Other ranges")
axes[0].legend(handles=[red_p, blue_p])

# Votes histogram
votes_clip = df["Votes"].clip(upper=df["Votes"].quantile(0.99))
axes[1].hist(votes_clip, bins=40, color="#2ecc71", edgecolor="white", linewidth=0.8, alpha=0.85)
axes[1].axvline(avg_votes, color="#e74c3c", linestyle="--", linewidth=2, label=f"Mean: {avg_votes}")
axes[1].axvline(median_votes, color="#f39c12", linestyle="-.", linewidth=2, label=f"Median: {median_votes}")
axes[1].set_title("Distribution of Votes (clipped at 99th pct)", fontsize=13)
axes[1].set_xlabel("Number of Votes")
axes[1].set_ylabel("Number of Restaurants")
axes[1].legend()

plt.tight_layout()
plt.savefig("Level2_Task1_Restaurant_Ratings.png", dpi=150, bbox_inches="tight")
print("\n[Saved] Level2_Task1_Restaurant_Ratings.png")
plt.close()

# ── Save Summary CSV ───────────────────────────────────────────────────────────
summary_df = pd.DataFrame({
    "Rating Range": rating_dist.index,
    "Count": rating_dist.values,
    "Percentage (%)": (rating_dist.values / total * 100).round(2)
})
summary_df.to_csv("Level2_Task1_Restaurant_Ratings_Summary.csv", index=False)

votes_summary = pd.DataFrame({
    "Metric": ["Average Votes", "Median Votes", "Max Votes", "Min Votes"],
    "Value": [avg_votes, median_votes, df["Votes"].max(), df["Votes"].min()]
})
votes_summary.to_csv("Level2_Task1_Votes_Summary.csv", index=False)
print("[Saved] Level2_Task1_Restaurant_Ratings_Summary.csv")
print("[Saved] Level2_Task1_Votes_Summary.csv")
