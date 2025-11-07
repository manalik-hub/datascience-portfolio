import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")

# ----------------------------
# 1. Load Dataset Robustly
# ----------------------------
path = r"C:\Users\manali\OneDrive\Desktop\data portfolio\project_6\training.1600000.processed.noemoticon.csv"

# Use low_memory=False to avoid DtypeWarning
df = pd.read_csv(path, encoding='latin-1', header=None, low_memory=False)

# Assign column names (Sentiment140 format)
df.columns = ['target','ids','date','flag','user','text']

# Print columns to verify
print("Columns in the dataset:\n", df.columns)

# ----------------------------
# 2. Simple Sentiment Analysis
# ----------------------------
positive_words = ['good', 'happy', 'love', 'great', 'excellent', 'awesome', 'fantastic']
negative_words = ['bad', 'sad', 'hate', 'terrible', 'awful', 'worst', 'poor']

def simple_sentiment(text):
    text = str(text).lower()
    if any(word in text for word in positive_words):
        return 'positive 😊'
    elif any(word in text for word in negative_words):
        return 'negative 😞'
    else:
        return 'neutral 😐'

df['sentiment'] = df['text'].apply(simple_sentiment)

# ----------------------------
# 3. Count Plot of Sentiment Distribution
# ----------------------------
plt.figure(figsize=(8,5))
sns.countplot(x='sentiment', data=df, palette=['green','gray','red'])
plt.title("Sentiment Distribution of Tweets")
plt.xlabel("Sentiment")
plt.ylabel("Number of Tweets")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig(r"C:\Users\manali\OneDrive\Desktop\data portfolio\project_6\project6_tweet_sentiment_simple.png")
plt.show()

# ----------------------------
# 4. Pie Chart of Sentiment Percentages
# ----------------------------
sentiment_counts = df['sentiment'].value_counts()
colors = ['green', 'gray', 'red']  # positive, neutral, negative

plt.figure(figsize=(6,6))
plt.pie(sentiment_counts, labels=sentiment_counts.index, autopct='%1.1f%%', colors=colors, startangle=140)
plt.title("Sentiment Distribution of Tweets")
plt.tight_layout()
plt.savefig(r"C:\Users\manali\OneDrive\Desktop\data portfolio\project_6\project6_tweet_sentiment_pie.png")
plt.show()

# ----------------------------
# 5. Optional: Print first 5 rows for verification
# ----------------------------
print("\nFirst 5 rows with sentiment:\n", df[['text','sentiment']].head())
