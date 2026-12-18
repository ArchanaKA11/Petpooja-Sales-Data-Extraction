
import sqlite3

conn = sqlite3.connect("sales_data.db")
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM sales_data")
print("Total records:", cursor.fetchone()[0])

cursor.execute("SELECT * FROM sales_data LIMIT 5")

print("\nFirst 5 records:")
for row in cursor.fetchall():
    print(row)

conn.close()
