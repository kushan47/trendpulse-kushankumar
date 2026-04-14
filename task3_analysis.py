import pandas as pd
import numpy as np

# Step 1: Load and Explore
# Load the cleaned CSV from Task 2
df = pd.read_csv("data/trends_clean.csv")

print(f"Loaded data: {df.shape}")

# Print first 5 rows
print("\nFirst 5 rows:")
print(df[["post_id", "title", "category", "score", "num_comments"]].head())

# Print average score and average num_comments
print(f"\nAverage score   : {df['score'].mean():,.0f}")
print(f"Average comments: {df['num_comments'].mean():,.0f}")

# Step 2: Basic Analysis with NumPy
scores = np.array(df["score"])

print("\n--- NumPy Stats ---")
print(f"Mean score   : {np.mean(scores):,.0f}")
print(f"Median score : {np.median(scores):,.0f}")
print(f"Std deviation: {np.std(scores):,.0f}")
print(f"Max score    : {np.max(scores):,.0f}")
print(f"Min score    : {np.min(scores):,.0f}")

# Which category has the most stories?
top_category = df["category"].value_counts().idxmax()
top_count = df["category"].value_counts().max()
print(f"\nMost stories in: {top_category} ({top_count} stories)")

# Which story has the most comments?
most_commented = df.loc[df["num_comments"].idxmax()]
print(f"\nMost commented story: \"{most_commented['title']}\" — {most_commented['num_comments']} comments")

# Step 3: Add New Columns
# engagement = num_comments / (score + 1)
df["engagement"] = df["num_comments"] / (df["score"] + 1)

# is_popular = True if score > average score, else False
avg_score = df["score"].mean()
df["is_popular"] = df["score"] > avg_score

# Step 4: Save the Result
df.to_csv("data/trends_analysed.csv", index=False)
print(f"\nSaved to data/trends_analysed.csv")