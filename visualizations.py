import json
import os
import pandas as pd
import matplotlib.pyplot as plt

# Load analysis results
file_path = "results/analysis_results.json"

with open(file_path, "r") as file:
    results = json.load(file)

print("Analysis Results")
print("----------------")
print(json.dumps(results, indent=4))
# Top 10 Products Revenue Chart

products = results["top_products"]

product_names = [item[0] for item in products]
product_revenue = [item[2] / 100000 for item in products]

plt.figure(figsize=(12, 6))

plt.bar(product_names, product_revenue)

plt.title("Top 10 Products by Revenue")
plt.xlabel("Product ID")
plt.ylabel("Revenue (in Lakhs)")

plt.xticks(rotation=45)

plt.tight_layout()

# Save chart
os.makedirs("visualizations", exist_ok=True)

plt.savefig("visualizations/top_10_products.png")

#plt.show()

print("Top 10 Products chart created successfully!")
# City-wise Sales Chart

cities = results["city_sales"]

city_names = [item[0] for item in cities]
city_revenue = [item[1] / 100000 for item in cities]

plt.figure(figsize=(12, 6))

plt.bar(city_names, city_revenue)

plt.title("City-wise Sales Analysis")
plt.xlabel("City")
plt.ylabel("Revenue (in Lakhs)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("visualizations/city_wise_sales.png")

plt.show()

print("City-wise Sales chart created successfully!")
# Revenue vs Discount Analysis

categories = ["Gross Revenue", "Total Discount", "Net Revenue"]

values = [
    results["gross_revenue"] / 10000000,
    results["total_discount"] / 10000000,
    results["net_revenue"] / 10000000
]

plt.figure(figsize=(9, 5))

plt.bar(categories, values)

plt.title("Revenue vs Discount Analysis")
plt.xlabel("Categories")
plt.ylabel("Amount (in Crores)")

plt.tight_layout()

plt.savefig("visualizations/revenue_vs_discount.png")

plt.show()

print("Revenue vs Discount chart created successfully!")
# Payment Mode Analysis

import sqlite3

connection = sqlite3.connect("database/sales.db")

query = """
SELECT
    pay_mode,
    SUM(qty * unit_price_inr - discount_inr) AS net_revenue
FROM sales
GROUP BY pay_mode
ORDER BY net_revenue DESC
"""

payment_data = connection.execute(query).fetchall()
connection.close()

payment_modes = [row[0] for row in payment_data]
revenues = [row[1] / 10000000 for row in payment_data]

plt.figure(figsize=(10, 6))

plt.bar(payment_modes, revenues)

plt.title("Payment Mode Analysis")
plt.xlabel("Payment Mode")
plt.ylabel("Net Revenue (in Crores)")

plt.tight_layout()
print("Saving payment chart...")
print("Payment data:", payment_data)

plt.savefig("visualizations/payment_mode_analysis.png")
print("Image saved successfully!")
plt.show()

print("Payment Mode chart created successfully!")
print("Payment Mode Section Reached!")