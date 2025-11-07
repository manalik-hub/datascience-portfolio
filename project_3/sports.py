import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
sns.set(style="whitegrid")

# Load dataset
df = pd.read_csv(r"C:\Users\manali\OneDrive\Desktop\data portfolio\project_3\FIFA23_official_data.csv", encoding='latin1')

# Print all column names
print("Columns in the dataset:\n", df.columns)

# Histogram of Overall rating
plt.figure(figsize=(12,6))
sns.histplot(df['Overall'], bins=30, kde=True, color='green')
plt.title("Player Overall Rating Distribution")
plt.xlabel("Overall Rating")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("project3_overall_distribution.png")
plt.show()

# Top 10 players by Overall rating
top_players = df[['Name','Overall','Potential']].sort_values(by='Overall', ascending=False).head(10)
print("\nTop 10 Players:\n", top_players)

# Correlation heatmap of numeric attributes
plt.figure(figsize=(12,8))
numeric_cols = df.select_dtypes(include='number').columns  # only numeric columns
sns.heatmap(df[numeric_cols].corr(), annot=True, fmt=".2f", cmap='coolwarm')
plt.title("Correlation Heatmap of FIFA Attributes")
plt.tight_layout()
plt.savefig("project3_corr_heatmap.png")
plt.show()

