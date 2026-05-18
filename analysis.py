import pandas as pd
import matplotlib.pyplot as plt

print("=== FUTURE_DS_01: Business Sales Performance Analytics ===\n")

df = pd.read_csv('sales_data_sample.csv')
df['ORDERDATE'] = pd.to_datetime(df['ORDERDATE'], dayfirst=True, errors='coerce')
print("Data Loaded:", df.shape)

monthly_revenue = df.groupby(df['ORDERDATE'].dt.to_period('M'))['SALES'].sum()
print("\n=== Revenue Trends by Month ===")
print(monthly_revenue)

top_products = df.groupby('PRODUCTLINE')['SALES'].sum().sort_values(ascending=False)
print("\n=== Top-Selling Product Lines ===")
print(top_products)

high_value = df[df['SALES'] > 5000][['ORDERNUMBER', 'ORDERDATE', 'SALES', 'COUNTRY', 'PRODUCTLINE']]
high_value.to_csv('high_value_orders.csv', index=False)
print(f"\nHigh-Value Orders Exported: {len(high_value)} orders")

regional_sales = df.groupby('COUNTRY')['SALES'].sum().sort_values(ascending=False).head(10)
print("\n=== Top 10 Countries ===")
print(regional_sales)

fig, axes = plt.subplots(2, 2, figsize=(15, 10))
monthly_revenue.plot(kind='line', ax=axes[0,0], marker='o', title='Monthly Revenue Trend')
top_products.head(7).plot(kind='bar', ax=axes[0,1], title='Top Product Lines')
regional_sales.head(7).plot(kind='bar', ax=axes[1,0], title='Top 7 Countries')
df['STATUS'].value_counts().plot(kind='pie', ax=axes[1,1], autopct='%1.1f%%', title='Order Status')
plt.tight_layout()
plt.savefig('sales_dashboard.png')
print("\nDashboard saved as sales_dashboard.png")

print("\n=== Actionable Recommendations ===")
print(f"1. Peak Month: {monthly_revenue.idxmax()} - increase inventory before this month")
print(f"2. Top Product: {top_products.index[0]} - allocate 40% marketing budget here")
print(f"3. Top Region: {regional_sales.index[0]} - expand sales operations")
print(f"4. VIP Focus: High-value orders contribute {(high_value['SALES'].sum()/df['SALES'].sum()*100):.1f}% of revenue")
