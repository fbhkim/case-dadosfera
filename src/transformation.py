import sqlite3
import pandas as pd
import os

DATA_DIR = "data"
DB_PATH = os.path.join(DATA_DIR, "olist.db")

def run_transformations():
    """Applies business logic and creates an enriched 'Gold' table."""
    print("Starting data transformation...")
    conn = sqlite3.connect(DB_PATH)
    
    # Transformation Logic:
    # 1. Join Orders, Items, and Products
    # 2. Calculate Total Order Value
    # 3. Classify Delivery Speed (Fast/Slow)
    
    query = """
    SELECT 
        o.order_id,
        o.customer_id,
        o.order_status,
        date(o.order_purchase_timestamp) as purchase_date,
        c.customer_state,
        p.product_category_name,
        SUM(oi.price) as total_products_value,
        SUM(oi.freight_value) as total_freight_value,
        SUM(oi.price + oi.freight_value) as total_order_value,
        julianday(o.order_delivered_customer_date) - julianday(o.order_purchase_timestamp) as delivery_days
    FROM orders o
    JOIN customers c ON o.customer_id = c.customer_id
    JOIN order_items oi ON o.order_id = oi.order_id
    JOIN products p ON oi.product_id = p.product_id
    WHERE o.order_status = 'delivered'
    GROUP BY o.order_id
    """
    
    print("Executing enrichment query...")
    df_gold = pd.read_sql(query, conn)
    
    # Python-side Transformations (easier for complex logic)
    df_gold["delivery_performance"] = df_gold["delivery_days"].apply(
        lambda x: "Fast" if x < 7 else ("Normal" if x < 15 else "Slow")
    )
    
    # Save back to DB as a new table
    print("Saving 'orders_enriched' table...")
    df_gold.to_sql("orders_enriched", conn, if_exists="replace", index=False)
    
    conn.close()
    print(f"Transformation complete. {len(df_gold)} enriched records created.")

if __name__ == "__main__":
    run_transformations()
