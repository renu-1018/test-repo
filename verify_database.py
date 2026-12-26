
import sqlite3

# Connect to database
connection = sqlite3.connect("database/sales.db")

cursor = connection.cursor()

# Count total records
cursor.execute("SELECT COUNT(*) FROM sales")

total_records = cursor.fetchone()[0]

print("Total records in database:", total_records)

# Display first 5 records
cursor.execute("SELECT * FROM sales LIMIT 5")

rows = cursor.fetchall()

print("\nFirst 5 records:")

for row in rows:
    print(row)

connection.close()
