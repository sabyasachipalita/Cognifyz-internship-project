"""
Cognifyz Technologies - Data Analysis Internship
Level 2 | Task 2: Cuisine Combination
- Most common cuisine combinations
- Whether certain combinations have higher ratings
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from itertools import combinations

df = pd.read_csv("Dataset_.csv")

# ── Extract combinations ───────────────────────────────────────────────────────
combo_data = []
for _, row in df.iterrows():
    if pd.isna(row["Cuisines"]):
        continue
    cuisines = [c.strip() for c in row["Cuisines"].split(",")]
    if len(cuisines) >= 2:
        for pair in combinations(sorted(cuisines), 2):
            combo_data.append({
                "combination": " + ".join(pair),
                "rating": row["Aggregate rating"]
            })
    else:
        combo_data.append({
            "combination": cuisines[0],
            "rating": row["Aggregate rating"]
        })

combo_df = pd.DataFrame(combo_data)
combo_counts = combo_df["combination"].value_counts()
top10_combos = combo_counts.head(10)

combo_avg_rating = combo_df.groupby("combination")["rating"].mean()
# Focus on pairs with count >= 5
common_combos = combo_counts[combo_counts >= 5].index
top10_rated = combo_avg_rating[common_combos].sort_values(ascending=False).head(10)

print("=" * 60)
print("  COGNIFYZ | Level 2 Task 2 – Cuisine Combinations")
print("=" * 60)
print("\nTop 10 Most Common Cuisine Combinations:")
for i, (combo, cnt) in enumerate(top10_combos.items(), 1):
    avg = round(combo_avg_rating.get(combo, 0), 2)
    print(f"  {i:2}. {combo:<35} Count: {cnt:<6} Avg Rating: {avg}")

print("\nTop 10 Cuisine Combinations by Average Rating (min 5 occurrences):")
for i, (combo, avg) in enumerate(top10_rated.items(), 1):
    cnt = combo_counts.get(combo, 0)
    print(f"  {i:2}. {combo:<35} Avg Rating: {round(avg,2):<6} Count: {cnt}")

# ── Visualisation ──────────────────────────────────────────────────────────────
fig, axes = plt.subplots(2, 1, figsize=(14, 14))
fig.suptitle("Cuisine Combination Analysis", fontsize=16, fontweight="bold")

# Most common combos
colors1 = plt.cm.Blues_r([i/len(top10_combos) * 0.6 + 0.3 for i in range(len(top10_combos))])
bars1 = axes[0].barh(top10_combos.index[::-1], top10_combos.values[::-1],
                      color=colors1[::-1], edgecolor="white")
axes[0].set_title("Top 10 Most Common Cuisine Combinations", fontsize=13)
axes[0].set_xlabel("Number of Restaurants")
for bar, val in zip(bars1, top10_combos.values[::-1]):
    axes[0].text(bar.get_width() + 1, bar.get_y() + bar.get_height()/2,
                 str(val), va="center", fontsize=9, fontweight="bold")

# Top rated combos
colors2 = plt.cm.Greens_r([i/len(top10_rated) * 0.6 + 0.3 for i in range(len(top10_rated))])
bars2 = axes[1].barh(top10_rated.index[::-1], top10_rated.values[::-1],
                      color=colors2[::-1], edgecolor="white")
axes[1].set_title("Top 10 Cuisine Combinations by Avg Rating (min 5 occurrences)", fontsize=13)
axes[1].set_xlabel("Average Rating")
axes[1].set_xlim(0, 5.5)
for bar, val in zip(bars2, top10_rated.values[::-1]):
    axes[1].text(bar.get_width() + 0.02, bar.get_y() + bar.get_height()/2,
                 f"{val:.2f}", va="center", fontsize=9, fontweight="bold")

plt.tight_layout()
plt.savefig("Level2_Task2_Cuisine_Combination.png", dpi=150, bbox_inches="tight")
print("\n[Saved] Level2_Task2_Cuisine_Combination.png")
plt.close()

# ── Save Summary ───────────────────────────────────────────────────────────────
top10_combos.reset_index().rename(columns={"index":"Combination","combination":"Count"}).to_csv(
    "Level2_Task2_Top_Combinations.csv", index=False)
top10_rated.reset_index().rename(columns={"combination":"Combination","rating":"Avg Rating"}).to_csv(
    "Level2_Task2_Top_Rated_Combinations.csv", index=False)
print("[Saved] Level2_Task2_Top_Combinations.csv")
print("[Saved] Level2_Task2_Top_Rated_Combinations.csv")
