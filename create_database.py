
import sqlite3
import os

# Create database folder path
os.makedirs("database", exist_ok=True)

# Connect to SQLite database
connection = sqlite3.connect("database/sales.db")

print("Database created successfully!")

# Close connection
connection.close()
