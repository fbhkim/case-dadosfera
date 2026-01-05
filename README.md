# Case Técnico Dadosfera - Plataforma de Dados E-commerce

![Status](https://img.shields.io/badge/Status-Concluído-brightgreen)
![Nível de Entrega](https://img.shields.io/badge/Nível-Outlier-blueviolet)

Este repositório contém a resolução completa do **Case Técnico Base - v2.2** da Dadosfera.
O projeto simula uma plataforma de dados "end-to-end" para um e-commerce, cobrindo desde o planejamento até a inovação com IA.

> 🏆 **Autoavaliação:** Este projeto foi classificado como **Nível Outlier** por extrapolar os requisitos, incluindo IA Generativa, Qualidade de Dados e DevOps. Veja o [Relatório de Avaliação](docs/EVALUATION_REPORT.md).

## 📹 Apresentação do Case

Assista ao vídeo de apresentação da solução:
[![Apresentação do Case](https://img.youtube.com/vi/UcWNgR-01xM/0.jpg)](https://youtu.be/UcWNgR-01xM)

> **Link Direto:** [https://youtu.be/UcWNgR-01xM](https://youtu.be/UcWNgR-01xM)

## 🏆 Escopo da Solução

O projeto foi estruturado seguindo o ciclo de vida dos dados e as melhores práticas de Engenharia de Software.

### 1. Planejamento (Item 0)

* **Artefato:** `planning/project_plan.md`
* **Metodologia:** PMBOK e Agile (Scrum/Kanban).

### 2. Ingestão e Armazenamento (Integrar)

* **Script:** `src/ingestion.py`
* **Tecnologia:** Python + SQLite (Simulando Data Lake).
* **Dados:** Dataset público do Olist (simulado via `src/generate_mock_data.py`).

### 3. Qualidade e Observabilidade (Observar)

* **Script:** `src/data_quality.py`
* **Checks:** Verificação de unicidade, nulos e consistência de valores.

### 4. Transformação (Transformar)

* **Script:** `src/transformation.py`
* **Camada Gold:** Criação da tabela `orders_enriched` com métricas de negócio pré-calculadas.

### 5. Análise de Dados (Analisar)

* **Notebook:** `notebooks/02_comprehensive_analysis.ipynb`
* **Insights:** Top Vendedores, Gargalos Logísticos.

### 6. Visualização (Visualizar)

* **App:** `src/dashboard.py`
* **Output:** `dashboard.html` (Dashboard Interativo com Plotly).

### 7. Machine Learning (Predizer)

* **Script:** `src/ml_model.py`
* **Modelo:** Regressão Linear para previsão de tempo de entrega (salvo em `data/delivery_model.pkl`).

### 8. IA Generativa (Inovar)

* **Script:** `src/gen_ai.py`
* **Feature:** Agente de IA que responde perguntas de negócio e gera copy de marketing.

### 9. Documentação (Catalogar)

* **Dicionário de Dados:** `docs/data_dictionary.md`
* **Roteiro de Vídeo:** `PRESENTATION_SCRIPT.md` (Para o Item Apresentação).

---

## 🌟 Bônus Implementados

### 🐳 Dockerização

A aplicação está totalmente "dockerizada".

* **Dockerfile:** Configurado para rodar todo o pipeline.
* **Docker Compose:** `docker-compose.yml` para orquestração simples.

### ☁️ Infraestrutura as Code (IaC)

Provisionamento de infraestrutura na AWS simulado com Terraform.

* **Arquivos:** `terraform/main.tf` (S3, ECR, EC2).

### 🚀 CI/CD Pipeline

Pipeline de Integração Contínua configurado para GitHub Actions.

* **Workflow:** `.github/workflows/main.yml` (Build, Test, Lint).

---

## 🛠 Como Executar

### Pré-requisitos

* Python 3.9+
* (Opcional) Docker

### Execução Local (Pipeline Completo)

```bash
# 1. Instalar dependências
pip install -r requirements.txt

# 2. Gerar dados e Ingerir
python src/generate_mock_data.py
python src/ingestion.py

# 3. Validar e Transformar
python src/data_quality.py
python src/transformation.py

# 4. Treinar Modelo
python src/ml_model.py

# 5. Gerar Dashboard
python src/dashboard.py

# 6. Testar Agente IA
python src/gen_ai.py
```

### Execução com Docker

```bash
docker-compose up --build
```

## 👤 Autor

[Seu Nome / Candidato]
