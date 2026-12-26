
import sqlite3

connection = sqlite3.connect("database/sales.db")
cursor = connection.cursor()

with open("sql/queries.sql", "r") as file:
    sql_script = file.read()

queries = sql_script.split(";")

for query in queries:
    if query.strip():
        cursor.execute(query)
        print("\nQuery:", query.strip())

        if cursor.description:
            for row in cursor.fetchall():
                print(row)

connection.close()

print("\nSQL analysis completed!")



