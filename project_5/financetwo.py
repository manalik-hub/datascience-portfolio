import pandas as pd
import matplotlib.pyplot as plt

# ----------------------------
# 1. Load Dataset
# ----------------------------
path = r"C:\Users\manali\OneDrive\Desktop\data portfolio\project_5\NIFTY 50-07-05-2025-to-07-11-2025.csv"
df = pd.read_csv(path, encoding='utf-8-sig')  # handle BOM character

# Clean column names
df.columns = df.columns.str.strip()
print("Columns in the dataset:\n", df.columns)

# Convert Date to datetime and sort
df['Date'] = pd.to_datetime(df['Date'])
df = df.sort_values('Date')

# ----------------------------
# 2. Daily Price Movement (Green/Red)
# ----------------------------
# Color based on day-to-day change
df['Color'] = df['Close'].diff().apply(lambda x: 'green' if x >= 0 else 'red')

plt.figure(figsize=(14,6))
plt.scatter(df['Date'], df['Close'], c=df['Color'], s=20)
plt.plot(df['Date'], df['Close'], color='blue', alpha=0.3)
plt.title("Daily NIFTY 50 Closing Prices (Green = Up, Red = Down)")
plt.xlabel("Date")
plt.ylabel("Closing Price")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig("project5_nifty_daily_colored.png")
plt.show()

# ----------------------------
# 3. Moving Averages (20-day & 50-day)
# ----------------------------
df['MA20'] = df['Close'].rolling(20).mean()
df['MA50'] = df['Close'].rolling(50).mean()

plt.figure(figsize=(14,6))
plt.plot(df['Date'], df['Close'], label='Close', color='blue')
plt.plot(df['Date'], df['MA20'], label='Short-term Trend (MA20)', color='orange', linestyle='--')
plt.plot(df['Date'], df['MA50'], label='Long-term Trend (MA50)', color='green', linestyle='--')
plt.title("NIFTY 50 Trends with Moving Averages")
plt.xlabel("Date")
plt.ylabel("Closing Price")
plt.legend()
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig("project5_nifty_ma.png")
plt.show()

# ----------------------------
# 4. Biggest Gains and Losses
# ----------------------------
df['Change'] = df['Close'].diff()

top_gains = df.nlargest(5, 'Change')[['Date','Close','Change']]
top_losses = df.nsmallest(5, 'Change')[['Date','Close','Change']]

print("\nTop 5 Up Days:\n", top_gains)
print("\nTop 5 Down Days:\n", top_losses)

# ----------------------------
# 5. Weekly Average Price
# ----------------------------
df['Week'] = df['Date'].dt.isocalendar().week
weekly_avg = df.groupby('Week')['Close'].mean()

plt.figure(figsize=(12,5))
plt.plot(weekly_avg.index, weekly_avg.values, marker='o', color='purple')
plt.title("Weekly Average Closing Price")
plt.xlabel("Week Number")
plt.ylabel("Average Closing Price")
plt.grid(True)
plt.tight_layout()
plt.savefig("project5_nifty_weekly_avg.png")
plt.show()
