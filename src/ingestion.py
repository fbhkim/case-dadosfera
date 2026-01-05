import pandas as pd
import sqlite3
import os

DATA_DIR = "data"
DB_PATH = os.path.join(DATA_DIR, "olist.db")

def ingest_to_sqlite():
    """Reads CSV files and loads them into SQLite database."""
    print("Starting ingestion to SQLite...")
    
    conn = sqlite3.connect(DB_PATH)
    
    files = {
        "customers": "olist_customers_dataset.csv",
        "sellers": "olist_sellers_dataset.csv",
        "products": "olist_products_dataset.csv",
        "orders": "olist_orders_dataset.csv",
        "order_items": "olist_order_items_dataset.csv",
        "reviews": "olist_order_reviews_dataset.csv"
    }
    
    for table_name, file_name in files.items():
        file_path = os.path.join(DATA_DIR, file_name)
        if os.path.exists(file_path):
            print(f"Loading {table_name}...")
            df = pd.read_csv(file_path)
            df.to_sql(table_name, conn, if_exists="replace", index=False)
            print(f"Loaded {len(df)} rows into '{table_name}'.")
        else:
            print(f"Warning: {file_name} not found.")
            
    conn.close()
    print(f"Ingestion complete. Database saved at {DB_PATH}")

if __name__ == "__main__":
    ingest_to_sqlite()
