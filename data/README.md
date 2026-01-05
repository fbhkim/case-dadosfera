# Base de Dados: Olist Brazilian E-Commerce

Para este case, utilizamos o conjunto de dados público de E-commerce Brasileiro da Olist.

## Origem dos Dados
Os dados estão disponíveis no Kaggle:
[Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

## Como Obter os Dados

1.  Acesse o link acima.
2.  Faça o download do arquivo `archive.zip`.
3.  Extraia os arquivos CSV para esta pasta (`data/`).

## Arquivos Esperados

*   `olist_customers_dataset.csv`
*   `olist_geolocation_dataset.csv`
*   `olist_order_items_dataset.csv`
*   `olist_order_payments_dataset.csv`
*   `olist_order_reviews_dataset.csv`
*   `olist_orders_dataset.csv`
*   `olist_products_dataset.csv`
*   `olist_sellers_dataset.csv`
*   `product_category_name_translation.csv`

## Dicionário de Dados (Resumo)

*   **Orders**: O núcleo do dataset. Conecta todos os outros módulos.
*   **Items**: Itens comprados em cada pedido.
*   **Products**: Informações sobre os produtos vendidos.
*   **Customers**: Informações sobre os clientes.
*   **Sellers**: Informações sobre os vendedores.
*   **Payments**: Informações de pagamento.
*   **Reviews**: Avaliações dos clientes.
*   **Geolocation**: Lat/Long de CEPs brasileiros.
