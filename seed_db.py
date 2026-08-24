import os
import sqlite3
import pandas as pd

DB_NAME = "synthio.db"

def seed_db():
    print(f"Creating local SQLite database '{DB_NAME}' from CSV files...")
    # Overwrite if exists
    if os.path.exists(DB_NAME):
        os.remove(DB_NAME)
        
    conn = sqlite3.connect(DB_NAME)
    csv_files = [f for f in os.listdir('.') if f.endswith('.csv')]
    
    if not csv_files:
        print("No CSV files found in the current directory.")
        return
        
    for f in csv_files:
        table_name = os.path.splitext(f)[0]
        print(f"Loading {f} into table {table_name}...")
        df = pd.read_csv(f)
        df.to_sql(table_name, conn, index=False, if_exists="replace")
        
    conn.close()
    print("Database seeding complete!")

if __name__ == "__main__":
    seed_db()
