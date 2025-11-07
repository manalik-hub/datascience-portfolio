import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import datetime as dt

sns.set(style="whitegrid")

# Load dataset
df = pd.read_csv(r"C:\Users\manali\OneDrive\Desktop\data portfolio\project_4\online_retail_II.csv", encoding='latin1')

# Print columns
print("Columns in the dataset:\n", df.columns)

# Preprocessing
df.dropna(subset=['Customer ID'], inplace=True)  # Drop missing Customer IDs
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])  # Convert to datetime
df = df[df['Quantity'] > 0]  # Keep only positive quantities
df['Revenue'] = df['Quantity'] * df['Price']  # Calculate revenue

# ----------------------------
# 1. Time-based Sales Analysis (Monthly Revenue)
# ----------------------------
df['InvoiceMonth'] = df['InvoiceDate'].dt.to_period('M')
monthly_sales = df.groupby('InvoiceMonth')['Revenue'].sum()
print("\nMonthly Revenue:\n", monthly_sales)

# Plot monthly revenue trend
plt.figure(figsize=(12,6))
monthly_sales.plot(marker='o', color='blue')
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("project4_monthly_revenue.png")
plt.show()

# ----------------------------
# 2. Customer Purchase Frequency / Revenue
# ----------------------------
# Top 10 customers by revenue
top_customers = df.groupby('Customer ID')['Revenue'].sum().sort_values(ascending=False).head(10)
print("\nTop 10 Customers by Revenue:\n", top_customers)

# Plot top 10 customers
plt.figure(figsize=(10,6))
sns.barplot(x=top_customers.values, y=top_customers.index, palette='magma')
plt.title("Top 10 Customers by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Customer ID")
plt.tight_layout()
plt.savefig("project4_top_customers.png")
plt.show()
