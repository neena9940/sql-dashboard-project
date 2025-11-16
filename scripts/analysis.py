# scripts/analysis.py
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("../dashboard", exist_ok=True)
conn = sqlite3.connect('../database/ecommerce_supply_chain.db')

# Query 1: Monthly Revenue (price is in order_items!)
query1 = """
SELECT 
    strftime('%Y-%m', o.order_purchase_timestamp) as month,
    SUM(oi.price) as revenue
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.order_purchase_timestamp IS NOT NULL
GROUP BY month
ORDER BY month;
"""

monthly_revenue = pd.read_sql_query(query1, conn)
# save csv file
monthly_revenue.to_csv('../dashboard/monthly_revenue.csv', index=False)

# ... rest of code ...

plt.figure(figsize=(12, 6))
plt.plot(monthly_revenue['month'], monthly_revenue['revenue'], marker='o')
plt.title('Monthly Revenue Trend')
plt.xlabel('Month')
plt.ylabel('Revenue ($)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('../dashboard/monthly_revenue.png')

# Query 2: Top Product Categories
query2 = """
SELECT 
    p.product_category_name as product_category,
    SUM(oi.price) as revenue
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
WHERE p.product_category_name IS NOT NULL
GROUP BY p.product_category_name
ORDER BY revenue DESC
LIMIT 10;
"""

top_categories = pd.read_sql_query(query2, conn)
top_categories.to_csv('../dashboard/top_categories.csv', index=False)

conn.close()
print("✅ Analysis completed!")