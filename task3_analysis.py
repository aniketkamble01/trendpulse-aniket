import pandas as pd
import os

def analyze_trends():
    csv_file = "data/cleaned_trends.csv"
    
    if not os.path.exists(csv_file):
        print("CSV file not found! Run Task 2 first.")
        return

    # Load data into a DataFrame
    df = pd.read_csv(csv_file)

    print("\n--- Basic Data Insights ---")
    # Calculate average score
    print(f"Average Story Score: {df['score'].mean():.2f}")

    # Count stories by category
    print("\nStories per Category:")
    print(df['category'].value_counts())

    # Find the most discussed story
    top_story = df.loc[df['num_comments'].idxmax()]
    print(f"\nMost Discussed Story: {top_story['title']} ({top_story['num_comments']} comments)")

if __name__ == "__main__":
    analyze_trends()