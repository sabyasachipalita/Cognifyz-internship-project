"""
Cognifyz Technologies - Data Analysis Internship
Level 1 | Task 4: Online Delivery
- Percentage of restaurants offering online delivery
- Compare average ratings: with vs without online delivery
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("Dataset_.csv")
total = len(df)

delivery_counts = df["Has Online delivery"].value_counts()
delivery_pct = (delivery_counts / total * 100).round(2)

avg_rating_with    = df[df["Has Online delivery"] == "Yes"]["Aggregate rating"].mean().round(3)
avg_rating_without = df[df["Has Online delivery"] == "No"]["Aggregate rating"].mean().round(3)

print("=" * 55)
print("  COGNIFYZ | Level 1 Task 4 – Online Delivery")
print("=" * 55)
print(f"\nTotal Restaurants: {total}")
print(f"\nRestaurants WITH online delivery   : {delivery_counts.get('Yes', 0)}  ({delivery_pct.get('Yes', 0)}%)")
print(f"Restaurants WITHOUT online delivery: {delivery_counts.get('No', 0)}  ({delivery_pct.get('No', 0)}%)")
print(f"\nAvg Rating  WITH delivery   : {avg_rating_with}")
print(f"Avg Rating WITHOUT delivery : {avg_rating_without}")
diff = round(avg_rating_with - avg_rating_without, 3)
print(f"Difference                  : {'+' if diff>=0 else ''}{diff}")

# ── Visualisation ──────────────────────────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle("Online Delivery Analysis", fontsize=16, fontweight="bold")

# Pie chart – delivery availability
colors_pie = ["#2ecc71", "#e74c3c"]
vals_pie   = [delivery_counts.get("Yes", 0), delivery_counts.get("No", 0)]
labels_pie = [f"With Delivery\n({delivery_pct.get('Yes',0)}%)",
              f"Without Delivery\n({delivery_pct.get('No',0)}%)"]
wedges, texts = axes[0].pie(vals_pie, labels=labels_pie, colors=colors_pie,
                             startangle=90, wedgeprops=dict(edgecolor="white", linewidth=2))
axes[0].set_title("Delivery Availability", fontsize=13)
for t in texts:
    t.set_fontsize(11)

# Bar chart – average rating comparison
categories = ["With Delivery", "Without Delivery"]
ratings    = [avg_rating_with, avg_rating_without]
bar_colors = ["#2ecc71", "#e74c3c"]
bars = axes[1].bar(categories, ratings, color=bar_colors, width=0.4,
                   edgecolor="white", linewidth=1.5)
axes[1].set_title("Average Rating: With vs Without Delivery", fontsize=13)
axes[1].set_ylabel("Average Rating")
axes[1].set_ylim(0, 5.5)
axes[1].axhline(y=np.mean(ratings), color="gray", linestyle="--", alpha=0.7, label="Overall mean")
for bar, val in zip(bars, ratings):
    axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05,
                 f"{val:.3f}", ha="center", va="bottom", fontsize=12, fontweight="bold")
axes[1].legend()

plt.tight_layout()
plt.savefig("Level1_Task4_Online_Delivery.png", dpi=150, bbox_inches="tight")
print("\n[Saved] Level1_Task4_Online_Delivery.png")
plt.close()

# ── Save Summary CSV ───────────────────────────────────────────────────────────
summary = pd.DataFrame({
    "Category": ["With Online Delivery", "Without Online Delivery"],
    "Count": [delivery_counts.get("Yes", 0), delivery_counts.get("No", 0)],
    "Percentage (%)": [delivery_pct.get("Yes", 0), delivery_pct.get("No", 0)],
    "Average Rating": [avg_rating_with, avg_rating_without]
})
summary.to_csv("Level1_Task4_Online_Delivery_Summary.csv", index=False)
print("[Saved] Level1_Task4_Online_Delivery_Summary.csv")
