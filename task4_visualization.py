import pandas as pd
import matplotlib.pyplot as plt
import os

# Step 1: Setup
# Load the analysed CSV from Task 3
df = pd.read_csv("data/trends_analysed.csv")

# Create outputs/ folder if it doesn't exist
os.makedirs("outputs", exist_ok=True)

print(f"Loaded {len(df)} stories for visualization")

# ─────────────────────────────────────────
# Chart 1: Top 10 Stories by Score
# Horizontal bar chart
# ─────────────────────────────────────────
top10 = df.nlargest(10, "score")

# Shorten titles longer than 50 characters
top10 = top10.copy()
top10["short_title"] = top10["title"].apply(
    lambda t: t[:50] + "..." if len(t) > 50 else t
)

fig1, ax1 = plt.subplots(figsize=(10, 6))
ax1.barh(top10["short_title"], top10["score"], color="steelblue")
ax1.set_xlabel("Score (Upvotes)")
ax1.set_ylabel("Story Title")
ax1.set_title("Top 10 HackerNews Stories by Score")
ax1.invert_yaxis()  # Highest score on top
plt.tight_layout()
plt.savefig("outputs/chart1_top_stories.png")
plt.close()
print("Saved: outputs/chart1_top_stories.png")

# ─────────────────────────────────────────
# Chart 2: Stories per Category
# Bar chart with different colour per bar
# ─────────────────────────────────────────
category_counts = df["category"].value_counts()
colors = ["#e74c3c", "#3498db", "#2ecc71", "#f39c12", "#9b59b6"]

fig2, ax2 = plt.subplots(figsize=(8, 5))
ax2.bar(category_counts.index, category_counts.values, color=colors)
ax2.set_xlabel("Category")
ax2.set_ylabel("Number of Stories")
ax2.set_title("Number of Stories per Category")
plt.tight_layout()
plt.savefig("outputs/chart2_categories.png")
plt.close()
print("Saved: outputs/chart2_categories.png")

# ─────────────────────────────────────────
# Chart 3: Score vs Comments (Scatter)
# Colour by is_popular column
# ─────────────────────────────────────────
popular = df[df["is_popular"] == True]
not_popular = df[df["is_popular"] == False]

fig3, ax3 = plt.subplots(figsize=(8, 6))
ax3.scatter(not_popular["score"], not_popular["num_comments"],
            color="gray", alpha=0.6, label="Not Popular")
ax3.scatter(popular["score"], popular["num_comments"],
            color="red", alpha=0.7, label="Popular")
ax3.set_xlabel("Score (Upvotes)")
ax3.set_ylabel("Number of Comments")
ax3.set_title("Score vs Comments")
ax3.legend()
plt.tight_layout()
plt.savefig("outputs/chart3_scatter.png")
plt.close()
print("Saved: outputs/chart3_scatter.png")

# ─────────────────────────────────────────
# BONUS: Combined Dashboard
# All 3 charts in one figure
# ─────────────────────────────────────────
fig, axes = plt.subplots(1, 3, figsize=(18, 6))
fig.suptitle("TrendPulse Dashboard", fontsize=16, fontweight="bold")

# Dashboard Chart 1 - Top 10
axes[0].barh(top10["short_title"], top10["score"], color="steelblue")
axes[0].set_title("Top 10 Stories by Score")
axes[0].set_xlabel("Score")
axes[0].invert_yaxis()

# Dashboard Chart 2 - Categories
axes[1].bar(category_counts.index, category_counts.values, color=colors)
axes[1].set_title("Stories per Category")
axes[1].set_xlabel("Category")
axes[1].set_ylabel("Count")

# Dashboard Chart 3 - Scatter
axes[2].scatter(not_popular["score"], not_popular["num_comments"],
                color="gray", alpha=0.6, label="Not Popular")
axes[2].scatter(popular["score"], popular["num_comments"],
                color="red", alpha=0.7, label="Popular")
axes[2].set_title("Score vs Comments")
axes[2].set_xlabel("Score")
axes[2].set_ylabel("Comments")
axes[2].legend()

plt.tight_layout()
plt.savefig("outputs/dashboard.png")
plt.close()
print("Saved: outputs/dashboard.png")

print("\nAll charts saved to outputs/ folder!")