if __name__ == "__main__":
    print("Running Sales Analytics Project")
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("/Users/shahrukhkhan/sql_learning/practice.db")
print("Connected to database")

query_orders = """
SELECT
c.name AS customer_name,
o.order_date,
p.product_name,
s.quantity,
p.price * s.quantity AS total_amount
FROM sales s
JOIN orders o ON s.order_id = o.order_id
JOIN customers c ON o.customer_id = c.customer_id
JOIN products p ON s.product_id = p.product_id
ORDER BY o.order_date;
"""

df_orders = pd.read_sql_query(query_orders, conn)

print("\n--- ORDER DETAILS ---")
print(df_orders)

query_customer_total = """
SELECT
c.name AS customer_name,
SUM(p.price * s.quantity) AS total_spent
FROM sales s
JOIN orders o ON s.order_id = o.order_id
JOIN customers c ON o.customer_id = c.customer_id
JOIN products p ON s.product_id = p.product_id
GROUP BY c.name
ORDER BY total_spent DESC;
"""
df_customer_total = pd.read_sql_query(query_customer_total, conn)

print("\n--- TOTAL SPENT PER CUSTOMER ---")
print(df_customer_total)

query_product_sales = """
SELECT
p.product_name,
SUM(p.price * s.quantity) AS total_revenue
FROM sales s
JOIN products p ON s.product_id = p.product_id
GROUP BY p.product_name
ORDER BY total_revenue DESC;
"""
df_product_sales = pd.read_sql_query(query_product_sales, conn)

print("\n--- PRODUCT REVENUE ---")
print(df_product_sales)

print("\n--- VALIDATION USING PANDAS ---")

pandas_customer_total = (
    df_orders.groupby("customer_name")["total_amount"].sum().reset_index().sort_values(by="total_amount", ascending=False)
)

print("\n--- Pandas calculated customer totals ---")
print(pandas_customer_total)

top_customer = pandas_customer_total.iloc[0]

print("\n--- TOP CUSTOMER ---")
print(f"Customer: {top_customer['customer_name']}")
print(f"Toal Spent: {top_customer['total_amount']}")

avg_order_value = df_orders["total_amount"].mean()

print("\n--- AVERAGE ORDER VALUE ---")
print(avg_order_value)

orders_per_customer = (
    df_orders.groupby("customer_name")["order_date"].count()
    .reset_index(name="order_count")
)
print("\n--- ORDERS PER CUSTOMER ---")
print(orders_per_customer)

import matplotlib.pyplot as plt
plt.figure(figsize=(6, 4))
plt.bar(pandas_customer_total["customer_name"], pandas_customer_total["total_amount"])

plt.title("Total Spending Per Customer")
plt.xlabel("Customer")
plt.ylabel("Toal Amount Spent")
plt.tight_layout()
plt.show()

plt.figure(figsize=(6, 4))
plt.bar(df_product_sales["product_name"], df_product_sales["total_revenue"])
plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Total Revenue")
plt.tight_layout()
plt.show()

plt.figure(figsize=(6, 4))
plt.bar(orders_per_customer["customer_name"], orders_per_customer["order_count"])
plt.title("Orders Per Customer")
plt.xlabel("Customer")
plt.ylabel("Numbers of Orders")
plt.tight_layout()
plt.show()
