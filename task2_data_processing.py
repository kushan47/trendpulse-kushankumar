import pandas as pd
import glob
import os

# Step 1: Load the JSON file from data/ folder
# Find the JSON file automatically (trends_YYYYMMDD.json)
json_files = glob.glob("data/trends_*.json")

if not json_files:
    print("No JSON file found in data/ folder. Run task1 first.")
    exit()

# Pick the most recent file if multiple exist
json_file = sorted(json_files)[-1]

# Load into Pandas DataFrame
df = pd.read_json(json_file)
print(f"Loaded {len(df)} stories from {json_file}")

# Step 2: Clean the Data

# 2a. Remove duplicates based on post_id
df = df.drop_duplicates(subset="post_id")
print(f"After removing duplicates: {len(df)}")

# 2b. Drop rows where post_id, title, or score is missing
df = df.dropna(subset=["post_id", "title", "score"])
print(f"After removing nulls: {len(df)}")

# 2c. Make sure score and num_comments are integers
df["score"] = df["score"].astype(int)
df["num_comments"] = df["num_comments"].fillna(0).astype(int)

# 2d. Remove low quality — stories where score < 5
df = df[df["score"] >= 5]
print(f"After removing low scores: {len(df)}")

# 2e. Strip extra whitespace from title column
df["title"] = df["title"].str.strip()

# Step 3: Save as CSV
output_file = "data/trends_clean.csv"
df.to_csv(output_file, index=False)
print(f"\nSaved {len(df)} rows to {output_file}")

# Print stories per category summary
print("\nStories per category:")
print(df["category"].value_counts().to_string())
