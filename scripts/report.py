import pandas as pd
import sqlite3

conn = sqlite3.connect('database/customers.db')

df = pd.read_sql_query(
    "SELECT * FROM customers",
    conn
)

print("\n===== DATA QUALITY REPORT =====")
print(f"Total Clean Records: {len(df)}")
print("\nStored Records:")
print(df)

conn.close()