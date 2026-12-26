
import sqlite3
import pandas as pd

# Read cleaned sales data
df = pd.read_csv("out/clean_sales.csv")

# Connect to database
connection = sqlite3.connect("database/sales.db")

# Import CSV data into SQLite
df.to_sql(
    "sales",
    connection,
    if_exists="replace",
    index=False
)

print("Sales data imported successfully!")
print("Total records:", len(df))

connection.close()
