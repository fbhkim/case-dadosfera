import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os

import sqlite3

DATA_DIR = "data"
DB_PATH = os.path.join(DATA_DIR, "olist.db")
OUTPUT_FILE = "dashboard.html"

def load_data():
    print("Loading data from SQLite...")
    conn = sqlite3.connect(DB_PATH)
    
    query = """
    SELECT 
        o.order_id,
        o.order_status,
        o.order_purchase_timestamp,
        o.order_delivered_customer_date,
        p.product_category_name,
        c.customer_state,
        r.review_comment_message,
        r.review_score
    FROM orders o
    LEFT JOIN order_items oi ON o.order_id = oi.order_id
    LEFT JOIN products p ON oi.product_id = p.product_id
    LEFT JOIN customers c ON o.customer_id = c.customer_id
    LEFT JOIN reviews r ON o.order_id = r.order_id
    """
    
    df = pd.read_sql(query, conn)
    conn.close()
    
    # Convert dates
    df["order_purchase_timestamp"] = pd.to_datetime(df["order_purchase_timestamp"])
    df["order_delivered_customer_date"] = pd.to_datetime(df["order_delivered_customer_date"])
    
    return df, df # Returning same DF as reviews are joined

def analyze_sales(df):
    print("Analyzing sales...")
    # Daily Orders
    daily_orders = df.groupby(df["order_purchase_timestamp"].dt.date).size().reset_index(name="count")
    fig_sales = px.line(daily_orders, x="order_purchase_timestamp", y="count", title="Evolução Diária de Pedidos")
    
    # Top Categories
    top_cats = df["product_category_name"].value_counts().head(10).reset_index()
    top_cats.columns = ["category", "count"]
    fig_cats = px.bar(top_cats, x="category", y="count", title="Top 10 Categorias de Produtos")
    
    return fig_sales, fig_cats

def analyze_logistics(df):
    print("Analyzing logistics...")
    # Delivery Time Calculation
    df["delivery_days"] = (df["order_delivered_customer_date"] - df["order_purchase_timestamp"]).dt.days
    df_delivered = df.dropna(subset=["delivery_days"])
    
    fig_hist = px.histogram(df_delivered, x="delivery_days", nbins=30, title="Distribuição do Tempo de Entrega (Dias)")
    
    # Delivery Performance by State
    state_perf = df_delivered.groupby("customer_state")["delivery_days"].mean().reset_index().sort_values("delivery_days")
    fig_state = px.bar(state_perf, x="customer_state", y="delivery_days", title="Tempo Médio de Entrega por Estado")
    
    return fig_hist, fig_state

def analyze_sentiment(reviews):
    print("Analyzing sentiment (Simulation)...")
    # Simple keyword based sentiment
    def get_sentiment(text):
        if not isinstance(text, str): return "Neutral"
        text = text.lower()
        if any(w in text for w in ["otimo", "bom", "excelente", "rapido", "adorei"]):
            return "Positive"
        if any(w in text for w in ["ruim", "pessimo", "demorado", "quebrado", "horrivel"]):
            return "Negative"
        return "Neutral"

    reviews["sentiment"] = reviews["review_comment_message"].apply(get_sentiment)
    
    sent_counts = reviews["sentiment"].value_counts().reset_index()
    sent_counts.columns = ["sentiment", "count"]
    
    fig_sent = px.pie(sent_counts, values="count", names="sentiment", title="Análise de Sentimento dos Reviews (Simulado)",
                      color="sentiment", color_discrete_map={"Positive":"green", "Negative":"red", "Neutral":"gray"})
    
    return fig_sent

def generate_dashboard():
    df, reviews = load_data()
    
    fig_sales, fig_cats = analyze_sales(df)
    fig_hist, fig_state = analyze_logistics(df)
    fig_sent = analyze_sentiment(reviews)
    
    print(f"Generating {OUTPUT_FILE}...")
    with open(OUTPUT_FILE, 'w', encoding="utf-8") as f:
        f.write("<html><head><title>Dadosfera Case Dashboard</title></head><body>")
        f.write("<h1 style='text-align:center'>Dashboard Analítico - Case Dadosfera</h1>")
        f.write("<h3 style='text-align:center'>Visão Geral de Vendas e Logística</h3>")
        
        f.write(fig_sales.to_html(full_html=False, include_plotlyjs='cdn'))
        f.write(fig_cats.to_html(full_html=False, include_plotlyjs='cdn'))
        f.write("<hr>")
        f.write("<h3 style='text-align:center'>Performance Logística</h3>")
        f.write(fig_hist.to_html(full_html=False, include_plotlyjs='cdn'))
        f.write(fig_state.to_html(full_html=False, include_plotlyjs='cdn'))
        f.write("<hr>")
        f.write("<h3 style='text-align:center'>Análise de Sentimento (IA Generativa Sim.)</h3>")
        f.write(fig_sent.to_html(full_html=False, include_plotlyjs='cdn'))
        
        f.write("</body></html>")
    
    print("Dashboard generated successfully!")

if __name__ == "__main__":
    generate_dashboard()
