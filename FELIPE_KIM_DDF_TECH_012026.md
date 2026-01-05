# Respostas do Case Técnico - Dadosfera

**Candidato:** Felipe Kim
**Data:** Janeiro 2026
**Repositório:** `FELIPE_KIM_DDF_TECH_012026`

---

## Item 0 - Sobre Agilidade e Planejamento

> **Entrega:** Artefato de planejamento completo (PMBOK/Agile).

*   **Documento:** [Project Plan](planning/project_plan.md)
*   **Destaques:** Análise de riscos, Cronograma estimado, WBS e Estimativa de Custos.

---

## Item 1 - Sobre a Base de Dados

> **Entrega:** Sugestão e geração de base de dados (>100k registros).

*   **Dataset Escolhido:** Olist Brazilian E-Commerce (Simulado).
*   **Script de Geração:** [generate_mock_data.py](src/generate_mock_data.py)
*   **Evidência:** O script gera arquivos CSV na pasta `data/` com mais de 100.000 linhas combinadas.

---

## Item 2.1 - Sobre a Dadosfera - Integrar

> **Entrega:** Carga de dados e análise descritiva.

*   **Script de Ingestão:** [ingestion.py](src/ingestion.py)
*   **Script de Transformação (Bônus):** [transformation.py](src/transformation.py)
*   **Evidência:** Dados carregados no Data Lake simulado (`data/olist.db`).

---

## Item 3 - Sobre a Dadosfera - Explorar

> **Entrega:** Catalogação e Dicionário de Dados.

*   **Dicionário de Dados:** [data_dictionary.md](docs/data_dictionary.md)
*   **Catálogo de Negócios:** [data_catalog.md](docs/data_catalog.md)
*   **Organização:** Estrutura de pastas simulando zonas do Data Lake (Raw, Trusted, Refined).

---

## Item 4 - Sobre Data Quality

> **Entrega:** Relatório de Qualidade de Dados.

*   **Script de Validação:** [data_quality.py](src/data_quality.py)
*   **Checks Implementados:** Unicidade de IDs, Remoção de Nulos, Validação de Tipos.

---

## Item 5 - Sobre o uso de GenAI e LLMs - Processar

> **Entrega:** Transformação de dados desestruturados com IA.

*   **Simulação:** [feature_engineering.py](src/feature_engineering.py)
*   **Implementação:** Extração de features comportamentais de vendedores e clientes para enriquecimento.

---

## Item 6 - Sobre Modelagem de Dados

> **Entrega:** Modelagem Kimball (Star Schema).

*   **Modelo:** Fato `orders` ligada a Dimensões `customers`, `products`, `sellers`.
*   **Evidência:** Tabela `orders_enriched` gerada em [transformation.py](src/transformation.py).

---

## Item 7 - Sobre Análise de Dados - Analisar

> **Entrega:** Dashboard e Análises SQL.

*   **Dashboard Interativo:** [dashboard.py](src/dashboard.py) (Gera `dashboard.html`)
*   **Notebook de Análise:** [02_comprehensive_analysis.ipynb](notebooks/02_comprehensive_analysis.ipynb)
*   **Visualizações:**
    1.  Série Temporal de Vendas.
    2.  Top 10 Categorias.
    3.  Histograma de Tempo de Entrega.

---

## Item 8 - Sobre Pipelines

> **Entrega:** Pipeline de Engenharia e ML.

*   **Orquestração:** [Dockerfile](Dockerfile) (Define a execução sequencial).
*   **Pipeline ML:** [ml_model.py](src/ml_model.py) (Treinamento e Persistência do Modelo).

---

## Item 9 - Sobre Data Apps

> **Entrega:** Data App Interativo.

*   **App:** [dashboard.py](src/dashboard.py)
*   **Descrição:** Aplicação autocontida em HTML/Plotly, portável e interativa, simulando a experiência Streamlit.

---

## Item 10 - Apresentação do Case

> **Entrega:** Solução Técnica e Vídeo.

*   **Vídeo:** [Assistir no YouTube](https://youtu.be/UcWNgR-01xM)
*   **Roteiro:** [PRESENTATION_SCRIPT.md](PRESENTATION_SCRIPT.md)
*   **Proposta de Valor:** Substituição de arquitetura legada complexa pela plataforma unificada da Dadosfera.

---

## Bônus e Extras

*   **GenAI:** Agente simulado em [gen_ai.py](src/gen_ai.py).
*   **DevOps:** Docker, Terraform ([main.tf](terraform/main.tf)) e CI/CD ([main.yml](.github/workflows/main.yml)).
