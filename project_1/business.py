import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")

# Load CSV with encoding
df = pd.read_csv(
    r"C:\Users\manali\OneDrive\Desktop\data portfolio\project_1\sales_data_sample.csv",
    encoding='latin1'
)

# Strip whitespace from column names
df.columns = df.columns.str.strip()

# Correct column names for your dataset
date_col = 'ORDERDATE'
sales_col = 'SALES'

# Convert to datetime
df[date_col] = pd.to_datetime(df[date_col], errors='coerce')

# Drop rows with invalid dates
df = df.dropna(subset=[date_col])

# Group sales by date
df_grouped = df.groupby(date_col)[sales_col].sum().reset_index()

# Plot sales trend over time
plt.figure(figsize=(12,6))
sns.lineplot(x=date_col, y=sales_col, data=df_grouped, marker='o')
plt.title("Sales Trend Over Time")
plt.xlabel("Order Date")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("project1_sales_trend.png")
plt.show()

# Print first 5 rows
print(df_grouped.head())
