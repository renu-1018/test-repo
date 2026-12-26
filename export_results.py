
import sqlite3
import json
import os

# Create results folder
os.makedirs("results", exist_ok=True)

# Connect to SQLite database
connection = sqlite3.connect("database/sales.db")
cursor = connection.cursor()

# Store analysis results
results = {}

# 1. Total records
cursor.execute("SELECT COUNT(*) FROM sales")
results["total_records"] = cursor.fetchone()[0]

# 2. Total quantity
cursor.execute("SELECT SUM(qty) FROM sales")
results["total_quantity"] = cursor.fetchone()[0]

# 3. Gross revenue
cursor.execute("SELECT SUM(qty * unit_price_inr) FROM sales")
results["gross_revenue"] = cursor.fetchone()[0]

# 4. Total discount
cursor.execute("SELECT SUM(discount_inr) FROM sales")
results["total_discount"] = cursor.fetchone()[0]

# 5. Net revenue
results["net_revenue"] = (
    results["gross_revenue"] - results["total_discount"]
)

# 6. Top 10 products
cursor.execute("""
SELECT
    sku,
    SUM(qty),
    SUM(qty * unit_price_inr)
FROM sales
GROUP BY sku
ORDER BY SUM(qty * unit_price_inr) DESC
LIMIT 10
""")
results["top_products"] = cursor.fetchall()

# 7. City-wise sales
cursor.execute("""
SELECT
    city,
    SUM(qty * unit_price_inr)
FROM sales
GROUP BY city
ORDER BY SUM(qty * unit_price_inr) DESC
""")
results["city_sales"] = cursor.fetchall()

# Export results to JSON
with open("results/analysis_results.json", "w") as file:
    json.dump(results, file, indent=4)

connection.close()

print("Analysis results exported successfully!")
