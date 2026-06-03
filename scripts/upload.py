import pandas as pd
import sqlite3
import re
import logging

# Configure logging
logging.basicConfig(
    filename='logs/system.log',
    level=logging.INFO,
    format='%(asctime)s - %(message)s'
)

# Load data
df = pd.read_csv('data/customers.csv')

total_records = len(df)

# Email validation
def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return bool(re.match(pattern, str(email)))

# Count invalid records
invalid_records = len(df[~df['email'].apply(validate_email)])

# Keep valid records only
df = df[df['email'].apply(validate_email)]

# Count duplicates
duplicate_records = len(df[df.duplicated(
    subset=['name', 'email', 'phone']
)])

# Remove duplicates
df = df.drop_duplicates(
    subset=['name', 'email', 'phone']
)

clean_records = len(df)

# Save to database
conn = sqlite3.connect('database/customers.db')

df.to_sql(
    'customers',
    conn,
    if_exists='replace',
    index=False
)

conn.close()

# Logging
logging.info(f"Total Records: {total_records}")
logging.info(f"Invalid Records: {invalid_records}")
logging.info(f"Duplicate Records: {duplicate_records}")
logging.info(f"Clean Records Inserted: {clean_records}")

print("Data processing completed successfully!")