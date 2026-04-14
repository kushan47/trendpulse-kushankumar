
import requests
import json
import os
from datetime import datetime
import time

# Base URLs for HackerNews API
TOP_STORIES_URL = "https://hacker-news.firebaseio.com/v0/topstories.json"
ITEM_URL = "https://hacker-news.firebaseio.com/v0/item/{}.json"

# Header as required
HEADERS = {"User-Agent": "TrendPulse/1.0"}

# Category keywords (case-insensitive)
CATEGORIES = {
    "technology": ["ai", "software", "tech", "code", "computer", "data", "cloud", "api", "gpu", "llm"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["nfl", "nba", "fifa", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "nasa", "genome"],
    "entertainment": ["movie", "film", "music", "netflix", "game", "book", "show", "award", "streaming"]
}

MAX_PER_CATEGORY = 25  # 25 stories per category = 125 total


def assign_category(title):
    """Check title against keywords and return matching category."""
    title_lower = title.lower()
    for category, keywords in CATEGORIES.items():
        for keyword in keywords:
            if keyword in title_lower:
                return category
    return None  # No category matched


def fetch_top_story_ids():
    """Fetch the top 500 story IDs from HackerNews."""
    try:
        response = requests.get(TOP_STORIES_URL, headers=HEADERS)
        ids = response.json()
        return ids[:500]  # First 500 only
    except Exception as e:
        print(f"Failed to fetch story IDs: {e}")
        return []


def fetch_story(story_id):
    """Fetch a single story's details by ID."""
    try:
        response = requests.get(ITEM_URL.format(story_id), headers=HEADERS)
        return response.json()
    except Exception as e:
        print(f"Failed to fetch story {story_id}: {e}")
        return None


def main():
    # Step 1: Get top story IDs
    print("Fetching top story IDs...")
    story_ids = fetch_top_story_ids()
    print(f"Got {len(story_ids)} story IDs")

    # Track collected stories per category
    collected = {cat: [] for cat in CATEGORIES}

    # Step 2: Loop through each category
    for category in CATEGORIES:
        print(f"\nCollecting stories for category: {category}")

        for story_id in story_ids:
            # Stop if we have 25 for this category
            if len(collected[category]) >= MAX_PER_CATEGORY:
                break

            story = fetch_story(story_id)

            # Skip if fetch failed or no title
            if not story or "title" not in story:
                continue

            # Assign category
            story_category = assign_category(story["title"])

            # Only save if it matches current category
            if story_category == category:
                entry = {
                    "post_id": story.get("id"),
                    "title": story.get("title"),
                    "category": story_category,
                    "score": story.get("score", 0),
                    "num_comments": story.get("descendants", 0),
                    "author": story.get("by", "unknown"),
                    "collected_at": datetime.now().isoformat()
                }
                collected[category].append(entry)

        # Sleep 2 seconds between each category loop
        print(f"  Collected {len(collected[category])} stories. Sleeping 2s...")
        time.sleep(2)

    # Step 3: Flatten all stories into one list
    all_stories = []
    for cat_stories in collected.values():
        all_stories.extend(cat_stories)

    # Step 4: Save to data/ folder
    os.makedirs("data", exist_ok=True)
    filename = f"data/trends_{datetime.now().strftime('%Y%m%d')}.json"

    with open(filename, "w") as f:
        json.dump(all_stories, f, indent=2)

    print(f"\nCollected {len(all_stories)} stories. Saved to {filename}")


if __name__ == "__main__":
    main()


