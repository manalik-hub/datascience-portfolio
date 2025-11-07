import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
path = r"C:\Users\manali\OneDrive\Desktop\data portfolio\project_5\NIFTY 50-07-05-2025-to-07-11-2025.csv"
df = pd.read_csv(path, encoding='utf-8-sig')  # handle BOM character

# Strip spaces from column names
df.columns = df.columns.str.strip()

# Print cleaned columns
print("Columns after cleaning:\n", df.columns)

# Convert Date to datetime and sort
df['Date'] = pd.to_datetime(df['Date'])
df = df.sort_values('Date')

# Add color for up/down days
df['Color'] = df['Close'].diff().apply(lambda x: 'green' if x >= 0 else 'red')

# ----------------------------
# 1. Closing Price Trend with Green/Red
# ----------------------------
plt.figure(figsize=(14,6))
plt.scatter(df['Date'], df['Close'], c=df['Color'], s=15)  # green/red dots
plt.plot(df['Date'], df['Close'], color='blue', alpha=0.3)  # line for trend
plt.title("NIFTY 50 Closing Prices (Green = Up, Red = Down)")
plt.xlabel("Date")
plt.ylabel("Closing Price")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig("project5_nifty_6months_colored.png")
plt.show()

# ----------------------------
# 2. Moving Averages (20-day & 50-day)
# ----------------------------
df['MA20'] = df['Close'].rolling(20).mean()
df['MA50'] = df['Close'].rolling(50).mean()

plt.figure(figsize=(14,6))
plt.plot(df['Date'], df['Close'], label='Close', color='blue')
plt.plot(df['Date'], df['MA20'], label='MA20', color='orange', linestyle='--')
plt.plot(df['Date'], df['MA50'], label='MA50', color='green', linestyle='--')
plt.title("NIFTY 50 Close with 20-day & 50-day Moving Averages")
plt.xlabel("Date")
plt.ylabel("Closing Price")
plt.legend()
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig("project5_nifty_6months_ma.png")
plt.show()
