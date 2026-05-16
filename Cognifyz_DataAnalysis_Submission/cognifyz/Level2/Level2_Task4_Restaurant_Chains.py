"""
Cognifyz Technologies - Data Analysis Internship
Level 2 | Task 4: Restaurant Chains
- Identify restaurant chains (names appearing more than once)
- Analyze ratings and popularity of chains
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("Dataset_.csv")

# ── Identify chains ────────────────────────────────────────────────────────────
name_counts = df["Restaurant Name"].value_counts()
chains = name_counts[name_counts > 1]
standalone = name_counts[name_counts == 1]

chain_df = df[df["Restaurant Name"].isin(chains.index)].copy()
standalone_df = df[df["Restaurant Name"].isin(standalone.index)].copy()

chain_stats = chain_df.groupby("Restaurant Name").agg(
    Outlets=("Restaurant ID", "count"),
    Avg_Rating=("Aggregate rating", "mean"),
    Total_Votes=("Votes", "sum"),
    Avg_Votes=("Votes", "mean")
).round(2).sort_values("Outlets", ascending=False)

print("=" * 60)
print("  COGNIFYZ | Level 2 Task 4 – Restaurant Chains")
print("=" * 60)
print(f"\nTotal unique restaurant names : {len(name_counts)}")
print(f"Chains (appearing >1 time)    : {len(chains)}")
print(f"Standalone restaurants        : {len(standalone)}")
print(f"\nTop 15 Chains by Number of Outlets:")
print(chain_stats.head(15).to_string())

avg_chain_rating = chain_df["Aggregate rating"].mean().round(3)
avg_standalone_rating = standalone_df["Aggregate rating"].mean().round(3)
print(f"\nAvg Rating – Chains     : {avg_chain_rating}")
print(f"Avg Rating – Standalone : {avg_standalone_rating}")

# ── Visualisation ──────────────────────────────────────────────────────────────
fig, axes = plt.subplots(2, 2, figsize=(16, 13))
fig.suptitle("Restaurant Chain Analysis", fontsize=16, fontweight="bold")

# Top 15 chains by outlet count
top15 = chain_stats.head(15)
colors_outlets = plt.cm.Blues_r(np.linspace(0.3, 0.85, len(top15)))
axes[0, 0].barh(top15.index[::-1], top15["Outlets"][::-1], color=colors_outlets, edgecolor="white")
axes[0, 0].set_title("Top 15 Chains by Number of Outlets", fontsize=12)
axes[0, 0].set_xlabel("Outlet Count")

# Top 15 chains by avg rating (min 3 outlets)
chain_min3 = chain_stats[chain_stats["Outlets"] >= 3].sort_values("Avg_Rating", ascending=False).head(15)
colors_rating = plt.cm.Greens_r(np.linspace(0.3, 0.85, len(chain_min3)))
axes[0, 1].barh(chain_min3.index[::-1], chain_min3["Avg_Rating"][::-1], color=colors_rating, edgecolor="white")
axes[0, 1].set_title("Top 15 Chains by Avg Rating (min 3 outlets)", fontsize=12)
axes[0, 1].set_xlabel("Average Rating")
axes[0, 1].set_xlim(0, 5.5)
for i, (_, row) in enumerate(chain_min3[::-1].iterrows()):
    axes[0, 1].text(row["Avg_Rating"] + 0.03, i, f"{row['Avg_Rating']:.2f}", va="center", fontsize=8)

# Chain vs Standalone rating comparison
categories = ["Chain Restaurants", "Standalone Restaurants"]
ratings = [avg_chain_rating, avg_standalone_rating]
bar_c = ["#3498db", "#e74c3c"]
bars = axes[1, 0].bar(categories, ratings, color=bar_c, width=0.4, edgecolor="white", linewidth=1.5)
axes[1, 0].set_title("Avg Rating: Chain vs Standalone", fontsize=12)
axes[1, 0].set_ylabel("Average Rating")
axes[1, 0].set_ylim(0, 5.5)
for bar, val in zip(bars, ratings):
    axes[1, 0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05,
                    f"{val:.3f}", ha="center", fontweight="bold", fontsize=12)

# Top 15 chains by total votes (popularity)
top15_votes = chain_stats.sort_values("Total_Votes", ascending=False).head(15)
colors_votes = plt.cm.Oranges_r(np.linspace(0.3, 0.85, len(top15_votes)))
axes[1, 1].barh(top15_votes.index[::-1], top15_votes["Total_Votes"][::-1], color=colors_votes, edgecolor="white")
axes[1, 1].set_title("Top 15 Chains by Total Votes (Popularity)", fontsize=12)
axes[1, 1].set_xlabel("Total Votes")

plt.tight_layout()
plt.savefig("Level2_Task4_Restaurant_Chains.png", dpi=150, bbox_inches="tight")
print("\n[Saved] Level2_Task4_Restaurant_Chains.png")
plt.close()

# ── Save summary ───────────────────────────────────────────────────────────────
chain_stats.reset_index().to_csv("Level2_Task4_Chain_Analysis.csv", index=False)
print("[Saved] Level2_Task4_Chain_Analysis.csv")
