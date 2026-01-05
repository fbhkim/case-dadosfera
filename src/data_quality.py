import sqlite3
import pandas as pd
import os

DATA_DIR = "data"
DB_PATH = os.path.join(DATA_DIR, "olist.db")

def check_data_quality():
    """Runs basic data quality checks on the database."""
    print("Starting Data Quality Checks...")
    conn = sqlite3.connect(DB_PATH)
    
    checks = {
        "orders": [
            {"col": "order_id", "check": "unique"},
            {"col": "order_status", "check": "not_null"}
        ],
        "products": [
            {"col": "product_id", "check": "unique"},
            {"col": "product_category_name", "check": "not_null"}
        ],
        "orders_enriched": [
             {"col": "total_order_value", "check": "positive"}
        ]
    }
    
    issues_found = 0
    
    for table, rules in checks.items():
        print(f"Checking table: {table}")
        df = pd.read_sql(f"SELECT * FROM {table}", conn)
        
        for rule in rules:
            col = rule["col"]
            check_type = rule["check"]
            
            if check_type == "unique":
                if df[col].duplicated().any():
                    print(f"❌ FAIL: Duplicate values found in {table}.{col}")
                    issues_found += 1
                else:
                    print(f"✅ PASS: {table}.{col} is unique")
                    
            elif check_type == "not_null":
                nulls = df[col].isnull().sum()
                if nulls > 0:
                    print(f"⚠️ WARN: {nulls} nulls found in {table}.{col}")
                    # Not strictly a failure for this demo, just a warning
                else:
                    print(f"✅ PASS: {table}.{col} has no nulls")
            
            elif check_type == "positive":
                if (df[col] < 0).any():
                    print(f"❌ FAIL: Negative values found in {table}.{col}")
                    issues_found += 1
                else:
                    print(f"✅ PASS: {table}.{col} contains only positive values")

    conn.close()
    
    if issues_found == 0:
        print("\n🎉 All critical Data Quality checks passed!")
    else:
        print(f"\n🚫 Found {issues_found} critical data quality issues.")

if __name__ == "__main__":
    check_data_quality()
