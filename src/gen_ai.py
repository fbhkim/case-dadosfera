import sqlite3
import os
import random

# Simulating a GenAI Agent without external API keys
# This represents the "GenAI / LLM" layer of the Data Lifecycle

DATA_DIR = "data"
DB_PATH = os.path.join(DATA_DIR, "olist.db")

class RetailGenAIAgent:
    def __init__(self):
        self.system_prompt = "You are a helpful assistant for Olist e-commerce data."
        
    def generate_response(self, user_input):
        """Simulates LLM reasoning to answer data questions."""
        user_input = user_input.lower()
        
        if "quantos pedidos" in user_input or "total orders" in user_input:
            return self._query_total_orders()
        
        elif "vendas por estado" in user_input or "sales by state" in user_input:
            return self._query_sales_by_state()
            
        elif "email marketing" in user_input:
            return self._generate_marketing_copy()
            
        else:
            return "Desculpe, eu sou um agente simulado e só sei responder sobre 'total de pedidos', 'vendas por estado' ou 'gerar email marketing'."

    def _query_total_orders(self):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM orders")
        count = cursor.fetchone()[0]
        conn.close()
        return f"🤖 Baseado nos dados, temos um total de **{count} pedidos** registrados."

    def _query_sales_by_state(self):
        conn = sqlite3.connect(DB_PATH)
        df = pd.read_sql("SELECT customer_state, COUNT(*) as count FROM orders o JOIN customers c ON o.customer_id = c.customer_id GROUP BY customer_state ORDER BY count DESC LIMIT 3", conn)
        conn.close()
        
        top_states = df.to_dict('records')
        response = "🤖 Aqui estão os top 3 estados em vendas:\n"
        for row in top_states:
            response += f"- {row['customer_state']}: {row['count']} pedidos\n"
        return response

    def _generate_marketing_copy(self):
        # Simulating GenAI creative writing
        templates = [
            "Olá! Vimos que você gosta de produtos da categoria {category}. Confira nossas ofertas!",
            "Não perca! Frete grátis para {state} apenas hoje.",
            "Prezado cliente, seu pedido está a caminho. Avalie-nos com 5 estrelas!"
        ]
        return f"🤖 [Rascunho Gerado por IA]:\n\n'{random.choice(templates)}'"

import pandas as pd

if __name__ == "__main__":
    agent = RetailGenAIAgent()
    
    print("--- Simulação de Chat com Dados (GenAI) ---")
    print("Usuário: Quantos pedidos temos?")
    print(agent.generate_response("Quantos pedidos temos?"))
    print("\n")
    
    print("Usuário: Me mostre as vendas por estado.")
    print(agent.generate_response("Me mostre as vendas por estado"))
    print("\n")
    
    print("Usuário: Crie um email marketing.")
    print(agent.generate_response("Quero um email marketing"))
