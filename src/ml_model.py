import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
# from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
import sqlite3
import os
import joblib

# Setup
DATA_DIR = "data"
DB_PATH = os.path.join(DATA_DIR, "olist.db")
MODEL_PATH = os.path.join(DATA_DIR, "delivery_model.pkl")

def train_model():
    print("Connecting to database...")
    if not os.path.exists(DB_PATH):
        print("Database not found! Run ingestion first.")
        return

    conn = sqlite3.connect(DB_PATH)
    
    # Feature Engineering via SQL
    query = """
    SELECT 
        o.order_id,
        o.order_status,
        julianday(o.order_estimated_delivery_date) - julianday(o.order_purchase_timestamp) as estimated_days,
        p.product_weight_g,
        p.product_length_cm,
        p.product_height_cm,
        p.product_width_cm,
        s.seller_state,
        c.customer_state,
        julianday(o.order_delivered_customer_date) - julianday(o.order_purchase_timestamp) as actual_delivery_days
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    JOIN products p ON oi.product_id = p.product_id
    JOIN sellers s ON oi.seller_id = s.seller_id
    JOIN customers c ON o.customer_id = c.customer_id
    WHERE o.order_status = 'delivered'
      AND o.order_delivered_customer_date IS NOT NULL
    """
    
    df = pd.read_sql(query, conn)
    conn.close()
    
    print(f"Data loaded: {len(df)} rows.")
    
    # Preprocessing
    df = df.dropna()
    
    # Simple encoding for states (Frequency encoding or just dummies if small)
    # For simplicity, we'll just use numerical features + estimated days
    features = ["estimated_days", "product_weight_g", "product_length_cm", "product_height_cm", "product_width_cm"]
    target = "actual_delivery_days"
    
    X = df[features]
    y = df[target]
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print("Training Linear Regression (Lightweight)...")
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    # Evaluation
    y_pred = model.predict(X_test)
    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    
    print(f"Model Performance:")
    print(f"MSE: {mse:.2f}")
    print(f"R2: {r2:.2f}")
    
    # Save model
    joblib.dump(model, MODEL_PATH)
    print(f"Model saved to {MODEL_PATH}")

if __name__ == "__main__":
    train_model()
