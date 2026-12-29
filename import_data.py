
import sqlite3
import pandas as pd

# Read cleaned sales data
sales_df = pd.read_csv("out/clean_sales.csv")

# Read product data
products_df = pd.read_csv("data/products.csv")

# Connect to database
connection = sqlite3.connect("database/sales.db")

# Import sales table
sales_df.to_sql(
    "sales",
    connection,
    if_exists="replace",
    index=False
)

# Import products table
products_df.to_sql(
    "products",
    connection,
    if_exists="replace",
    index=False
)

print("Sales data imported successfully!")
print("Sales records:", len(sales_df))

print("Products data imported successfully!")
print("Product records:", len(products_df))

connection.close()

