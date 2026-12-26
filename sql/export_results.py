import sqlite3
import json
import os

os.makedirs("results", exist_ok=True)

connection = sqlite3.connect("database/sales.db")
cursor = connection.cursor()

results = {}

cursor.execute("SELECT COUNT(*) FROM sales")
results["total_records"] = cursor.fetchone()[0]

cursor.execute("SELECT SUM(qty) FROM sales")
results["total_quantity"] = cursor.fetchone()[0]

cursor.execute("SELECT SUM(qty * unit_price_inr) FROM sales")
results["gross_revenue"] = cursor.fetchone()[0]

cursor.execute("SELECT SUM(discount_inr) FROM sales")
results["total_discount"] = cursor.fetchone()[0]

results["net_revenue"] = (
    results["gross_revenue"] - results["total_discount"]
)

cursor.execute("""
SELECT sku, SUM(qty), SUM(qty * unit_price_inr)
FROM sales
GROUP BY sku
ORDER BY SUM(qty * unit_price_inr) DESC
LIMIT 10
""")

results["top_products"] = cursor.fetchall()

cursor.execute("""
SELECT city, SUM(qty * unit_price_inr)
FROM sales
GROUP BY city
ORDER BY SUM(qty * unit_price_inr) DESC
""")

results["city_sales"] = cursor.fetchall()

with open("results/analysis_results.json", "w") as file:
    json.dump(results, file, indent=4)

connection.close()

print("Analysis results exported successfully!")