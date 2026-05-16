"""
Cognifyz Technologies - Data Analysis Internship
Level 2 | Task 3: Geographic Analysis
- Plot restaurant locations using longitude & latitude
- Identify patterns/clusters in specific areas
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import matplotlib.colors as mcolors
import numpy as np

df = pd.read_csv("Dataset_.csv")
df_geo = df.dropna(subset=["Longitude", "Latitude"])
# Remove obvious zero/null placeholders
df_geo = df_geo[(df_geo["Longitude"] != 0) & (df_geo["Latitude"] != 0)]

print("=" * 55)
print("  COGNIFYZ | Level 2 Task 3 – Geographic Analysis")
print("=" * 55)
print(f"\nRestaurants with valid coordinates: {len(df_geo)}")

# Top countries/regions
top_cities = df_geo["City"].value_counts().head(5)
print("\nTop 5 cities (restaurant clusters):")
print(top_cities.to_string())

# ── Scatter plot coloured by rating ───────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(18, 8))
fig.suptitle("Geographic Distribution of Restaurants", fontsize=16, fontweight="bold")

norm = mcolors.Normalize(vmin=0, vmax=5)
cmap = cm.RdYlGn

sc1 = axes[0].scatter(
    df_geo["Longitude"], df_geo["Latitude"],
    c=df_geo["Aggregate rating"], cmap=cmap, norm=norm,
    s=10, alpha=0.55, linewidths=0
)
plt.colorbar(sc1, ax=axes[0], label="Aggregate Rating")
axes[0].set_title("All Restaurants – Coloured by Rating", fontsize=13)
axes[0].set_xlabel("Longitude")
axes[0].set_ylabel("Latitude")

# Zoom into the densest cluster (India – Zomato's main market)
india = df_geo[(df_geo["Latitude"].between(8, 37)) & (df_geo["Longitude"].between(68, 97))]
sc2 = axes[1].scatter(
    india["Longitude"], india["Latitude"],
    c=india["Aggregate rating"], cmap=cmap, norm=norm,
    s=12, alpha=0.6, linewidths=0
)
plt.colorbar(sc2, ax=axes[1], label="Aggregate Rating")
axes[1].set_title(f"India Cluster – {len(india)} Restaurants", fontsize=13)
axes[1].set_xlabel("Longitude")
axes[1].set_ylabel("Latitude")

plt.tight_layout()
plt.savefig("Level2_Task3_Geographic_Analysis.png", dpi=150, bbox_inches="tight")
print("\n[Saved] Level2_Task3_Geographic_Analysis.png")
plt.close()

# ── Cluster summary ────────────────────────────────────────────────────────────
# Count restaurants per city and save
city_geo = df_geo.groupby("City").agg(
    Count=("Restaurant ID", "count"),
    Avg_Lat=("Latitude", "mean"),
    Avg_Long=("Longitude", "mean"),
    Avg_Rating=("Aggregate rating", "mean")
).round(4).sort_values("Count", ascending=False)

city_geo.to_csv("Level2_Task3_Geographic_Clusters.csv")
print("[Saved] Level2_Task3_Geographic_Clusters.csv")

# ── Interactive HTML map using folium ──────────────────────────────────────────
try:
    import folium
    from folium.plugins import HeatMap

    m = folium.Map(location=[df_geo["Latitude"].mean(), df_geo["Longitude"].mean()],
                   zoom_start=4, tiles="CartoDB positron")
    heat_data = df_geo[["Latitude", "Longitude"]].dropna().values.tolist()
    HeatMap(heat_data, radius=8, blur=10, max_zoom=13).add_to(m)
    m.save("Level2_Task3_Interactive_Map.html")
    print("[Saved] Level2_Task3_Interactive_Map.html  (open in browser for interactive view)")
except Exception as e:
    print(f"[Info] Folium heatmap skipped: {e}")
