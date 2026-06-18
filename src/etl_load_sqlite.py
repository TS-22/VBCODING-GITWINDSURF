import sqlite3
import pandas as pd
import os

# Create data/db directory if it doesn't exist
os.makedirs('data/db', exist_ok=True)

# Read CSV file
csv_path = 'data/raw/customers_raw.csv'
df = pd.read_csv(csv_path)

# Connect to SQLite database
db_path = 'data/db/analytics.db'
conn = sqlite3.connect(db_path)

# Load CSV into SQLite table
df.to_sql('customers_raw', conn, if_exists='replace', index=False)

# Commit and close
conn.commit()
conn.close()

print(f"ETL complete: Loaded {len(df)} rows into {db_path}")
