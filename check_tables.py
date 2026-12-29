import sqlite3

connection = sqlite3.connect("database/sales.db")
cursor = connection.cursor()

print("TABLES:")
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
print(cursor.fetchall())

print("\nSALES COLUMNS:")
cursor.execute("PRAGMA table_info(sales)")
print(cursor.fetchall())

print("\nPRODUCTS COLUMNS:")
cursor.execute("PRAGMA table_info(products)")
print(cursor.fetchall())

connection.close()