import requests
import json
import os
import time
from datetime import datetime

def fetch_trending_data():
    """
    Task 1: Fetch trending stories from HackerNews API, 
    categorize them, and save to a JSON file.
    """
    
    # 1. Setup: Create 'data' directory if it doesn't exist
    if not os.path.exists('data'):
        os.makedirs('data')
        print("Created 'data' folder.")

    # 2. Define categories and their matching keywords (Case-insensitive)
    categories_map = {
        "technology": ["AI", "software", "tech", "code", "computer", "data", "cloud", "API", "GPU", "LLM"],
        "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
        "sports": ["NFL", "NBA", "FIFA", "sport", "game", "team", "player", "league", "championship"],
        "science": ["research", "study", "space", "physics", "biology", "discovery", "NASA", "genome"],
        "entertainment": ["movie", "film", "music", "Netflix", "game", "book", "show", "award", "streaming"]
    }

    # API Headers as requested
    headers = {"User-Agent": "TrendPulse/1.0"}
    
    # Storage for our final categorized stories
    final_stories = []
    
    # 3. Step 1: Fetch the list of top story IDs (First 500)
    print("Fetching top stories list from HackerNews...")
    try:
        top_stories_url = "https://hacker-news.firebaseio.com/v0/topstories.json"
        response = requests.get(top_stories_url, headers=headers)
        response.raise_for_status() # Check if request was successful
        story_ids = response.json()[:500]
    except Exception as e:
        print(f"Failed to fetch top stories: {e}")
        return

    # 4. Step 2: Fetch details for each story and categorize
    # We need up to 25 stories per category (Total max 125)
    for category, keywords in categories_map.items():
        category_count = 0
        print(f"Processing category: {category}...")

        for sid in story_ids:
            if category_count >= 25:
                break # Stop if we reached 25 stories for this category
            
            try:
                # Fetch individual story details
                item_url = f"https://hacker-news.firebaseio.com/v0/item/{sid}.json"
                item_res = requests.get(item_url, headers=headers)
                story = item_res.json()

                # Basic validation: ensure story has a title
                if not story or 'title' not in story:
                    continue

                title = story.get('title', "")
                
                # Check if any keyword matches the title (case-insensitive)
                if any(kw.lower() in title.lower() for kw in keywords):
                    # Extracting the 7 required fields
                    story_entry = {
                        "post_id": story.get('id'),
                        "title": title,
                        "category": category,
                        "score": story.get('score', 0),
                        "num_comments": story.get('descendants', 0), # 'descendants' is the comment count
                        "author": story.get('by', 'N/A'),
                        "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    }
                    
                    final_stories.append(story_entry)
                    category_count += 1
            
            except Exception:
                # If a single request fails, print and move on as per instructions
                print(f"Skipping story ID {sid} due to connection error.")
                continue

        # 5. Requirement: Wait 2 seconds between each category loop
        print(f"Finished {category}. Waiting 2 seconds...")
        time.sleep(2)

    # 6. Step 3: Save results to a JSON file
    date_str = datetime.now().strftime("%Y%m%d")
    file_path = f"data/trends_{date_str}.json"
    
    try:
        with open(file_path, 'w') as f:
            json.dump(final_stories, f, indent=4)
        
        # Final output message
        print("--- Extraction Complete ---")
        print(f"Collected {len(final_stories)} stories. Saved to {file_path}")
    
    except Exception as e:
        print(f"Error saving file: {e}")

if __name__ == "__main__":
    fetch_trending_data()