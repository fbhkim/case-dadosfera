import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta
import random

# Configuration
DATA_DIR = "data"
NUM_ORDERS = 1000
NUM_CUSTOMERS = 800
NUM_SELLERS = 50
NUM_PRODUCTS = 200

def generate_mock_data():
    """Generates mock data following the Olist structure."""
    print("Generating mock data...")
    
    # 1. Customers
    customer_ids = [f"cust_{i}" for i in range(NUM_CUSTOMERS)]
    customers = pd.DataFrame({
        "customer_id": customer_ids,
        "customer_unique_id": [f"unique_{i}" for i in range(NUM_CUSTOMERS)],
        "customer_zip_code_prefix": np.random.randint(10000, 99999, NUM_CUSTOMERS),
        "customer_city": np.random.choice(["Sao Paulo", "Rio de Janeiro", "Belo Horizonte", "Curitiba"], NUM_CUSTOMERS),
        "customer_state": np.random.choice(["SP", "RJ", "MG", "PR"], NUM_CUSTOMERS)
    })
    
    # 2. Sellers
    seller_ids = [f"seller_{i}" for i in range(NUM_SELLERS)]
    sellers = pd.DataFrame({
        "seller_id": seller_ids,
        "seller_zip_code_prefix": np.random.randint(10000, 99999, NUM_SELLERS),
        "seller_city": np.random.choice(["Sao Paulo", "Campinas", "Niteroi"], NUM_SELLERS),
        "seller_state": np.random.choice(["SP", "SP", "RJ"], NUM_SELLERS)
    })
    
    # 3. Products
    product_ids = [f"prod_{i}" for i in range(NUM_PRODUCTS)]
    categories = ["cama_mesa_banho", "beleza_saude", "esporte_lazer", "moveis_decoracao", "informatica_acessorios"]
    products = pd.DataFrame({
        "product_id": product_ids,
        "product_category_name": np.random.choice(categories, NUM_PRODUCTS),
        "product_weight_g": np.random.randint(100, 5000, NUM_PRODUCTS),
        "product_length_cm": np.random.randint(10, 100, NUM_PRODUCTS),
        "product_height_cm": np.random.randint(5, 50, NUM_PRODUCTS),
        "product_width_cm": np.random.randint(10, 100, NUM_PRODUCTS)
    })
    
    # 4. Orders
    order_ids = [f"order_{i}" for i in range(NUM_ORDERS)]
    start_date = datetime(2023, 1, 1)
    dates = [start_date + timedelta(days=np.random.randint(0, 365)) for _ in range(NUM_ORDERS)]
    
    orders = pd.DataFrame({
        "order_id": order_ids,
        "customer_id": np.random.choice(customer_ids, NUM_ORDERS),
        "order_status": np.random.choice(["delivered", "shipped", "processing", "canceled"], NUM_ORDERS, p=[0.9, 0.05, 0.03, 0.02]),
        "order_purchase_timestamp": dates,
        "order_approved_at": [d + timedelta(minutes=random.randint(10, 60)) for d in dates],
        "order_delivered_carrier_date": [d + timedelta(days=random.randint(1, 3)) for d in dates],
        "order_delivered_customer_date": [d + timedelta(days=random.randint(3, 15)) for d in dates],
        "order_estimated_delivery_date": [d + timedelta(days=random.randint(10, 20)) for d in dates]
    })
    
    # 5. Order Items
    order_items = []
    for order_id in order_ids:
        num_items = np.random.randint(1, 4)
        for i in range(num_items):
            order_items.append({
                "order_id": order_id,
                "order_item_id": i + 1,
                "product_id": np.random.choice(product_ids),
                "seller_id": np.random.choice(seller_ids),
                "shipping_limit_date": datetime.now(), # Placeholder
                "price": round(random.uniform(10.0, 500.0), 2),
                "freight_value": round(random.uniform(5.0, 50.0), 2)
            })
    order_items_df = pd.DataFrame(order_items)
    
    # 6. Reviews
    reviews = []
    positive_comments = ["Otimo produto", "Chegou rapido", "Recomendo", "Muito bom"]
    negative_comments = ["Demorou muito", "Veio quebrado", "Nao gostei", "Pessimo atendimento"]
    
    for order_id in order_ids:
        score = np.random.randint(1, 6)
        comment = ""
        if score >= 4:
            comment = np.random.choice(positive_comments) if random.random() > 0.5 else ""
        elif score <= 2:
            comment = np.random.choice(negative_comments) if random.random() > 0.3 else ""
            
        reviews.append({
            "review_id": f"rev_{order_id}",
            "order_id": order_id,
            "review_score": score,
            "review_comment_title": "",
            "review_comment_message": comment,
            "review_creation_date": datetime.now(),
            "review_answer_timestamp": datetime.now()
        })
    reviews_df = pd.DataFrame(reviews)
    
    # Save to CSV
    os.makedirs(DATA_DIR, exist_ok=True)
    
    customers.to_csv(os.path.join(DATA_DIR, "olist_customers_dataset.csv"), index=False)
    sellers.to_csv(os.path.join(DATA_DIR, "olist_sellers_dataset.csv"), index=False)
    products.to_csv(os.path.join(DATA_DIR, "olist_products_dataset.csv"), index=False)
    orders.to_csv(os.path.join(DATA_DIR, "olist_orders_dataset.csv"), index=False)
    order_items_df.to_csv(os.path.join(DATA_DIR, "olist_order_items_dataset.csv"), index=False)
    reviews_df.to_csv(os.path.join(DATA_DIR, "olist_order_reviews_dataset.csv"), index=False)
    
    print(f"Mock data generated in {DATA_DIR}/")

if __name__ == "__main__":
    generate_mock_data()
