import pandas as pd
import matplotlib.pyplot as plt
import os

def create_visualizations():
    # 1. Load the cleaned data
    csv_file = "data/cleaned_trends.csv"
    if not os.path.exists(csv_file):
        print("CSV file not found! Please run Task 2 and 3 first.")
        return
    
    df = pd.read_csv(csv_file)

    # 2. Plot 1: Number of Stories per Category (Bar Chart)
    plt.figure(figsize=(10, 6))
    category_counts = df['category'].value_counts()
    category_counts.plot(kind='bar', color='skyblue', edgecolor='black')
    
    plt.title('Number of Trending Stories by Category', fontsize=14)
    plt.xlabel('Category', fontsize=12)
    plt.ylabel('Count', fontsize=12)
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    # Save the bar chart
    plt.savefig('data/category_distribution.png')
    print("Bar chart saved as data/category_distribution.png")
    plt.show()

    # 3. Plot 2: Average Score per Category (Pie Chart)
    plt.figure(figsize=(8, 8))
    avg_scores = df.groupby('category')['score'].mean()
    avg_scores.plot(kind='pie', autopct='%1.1f%%', startangle=140, cmap='Pastel1')
    
    plt.title('Average Score Distribution by Category', fontsize=14)
    plt.ylabel('') # Removes the default 'score' label
    
    # Save the pie chart
    plt.savefig('data/score_analysis.png')
    print("Pie chart saved as data/score_analysis.png")
    plt.show()

if __name__ == "__main__":
    create_visualizations()