# ⚙️ Sistema de Organização e Análise de Dados: Manutenção Preditiva (Scania)

<div align="center">

[![Python](https://img.shields.io/badge/python-3.10+-blue.svg?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Testes Automatizados](https://img.shields.io/github/actions/workflow/status/LeandroLDA/projeto_final_disciplina_algoritmos_para_ciencia_de_dados/pytest.yml?style=for-the-badge&label=Testes%20Automatizados)](https://github.com/LeandroLDA/projeto_final_disciplina_algoritmos_para_ciencia_de_dados/actions)
![Commits](https://img.shields.io/github/commit-activity/t/LeandroLDA/projeto_final_disciplina_algoritmos_para_ciencia_de_dados?style=for-the-badge&label=commits)
![Último commit](https://img.shields.io/github/last-commit/LeandroLDA/projeto_final_disciplina_algoritmos_para_ciencia_de_dados?style=for-the-badge&label=%C3%BAltimo%20commit)
![Issues Abertas](https://img.shields.io/github/issues/LeandroLDA/projeto_final_disciplina_algoritmos_para_ciencia_de_dados?style=for-the-badge&color=blue&label=issues%20abertas)
![Issues Fechadas](https://img.shields.io/github/issues-closed/LeandroLDA/projeto_final_disciplina_algoritmos_para_ciencia_de_dados?style=for-the-badge&color=purple&label=issues%20fechadas)

</div>

Este repositório contém o sistema desenvolvido para o projeto final da disciplina de **Algoritmos para Ciência de Dados** do Mestrado Profissional (MECAI) do ICMC-USP.

O sistema integra algoritmos próprios implementados em Python, avaliando como as características dos dados e a frequência de consultas/atualizações afetam o desempenho computacional e as escolhas de projeto no contexto do **Monitoramento de Equipamentos Industriais**.

## 📌 Contexto e Base de Dados

O domínio escolhido aborda a manutenção preditiva em caminhões pesados, utilizando a base de dados real **SCANIA Component X Dataset**, composta por séries temporais multivariadas com leituras operacionais e registros de reparo.

Para adequação às restrições técnicas do projeto:
* Foi gerado um **identificador inteiro não negativo e único** para cada registro (`id_registro`) através de uma *window function* na extração via DuckDB, mantido imutável durante o ciclo de vida da instância.
* O atributo textual relevante ao domínio resulta do cruzamento das leituras com os rótulos de reparo (`train_tte.csv`), traduzindo o indicador de falha para a coluna `status_equipamento` (ex.: `'Falha e Reparo'` ou `'Operacao Normal'`).
* Foram preservados apenas os atributos numéricos cumulativos (ex.: `time_step`, `171_0`, `100_0`), descartando histogramas multidimensionais para otimizar o processamento dos algoritmos de busca e ordenação.

## 🏗️ Arquitetura e Estrutura de Pastas

O sistema segue o paradigma de Orientação a Objetos com contratos explícitos e injeção de dependências (**Padrão *Strategy***), permitindo intercambiar algoritmos sem alterar a lógica de serviço.

```text
📦 projeto_final_disciplina_algoritmos_para_ciencia_de_dados
 ┣ 📂 .github
 ┃ ┣ 📂 ISSUE_TEMPLATE      # Padrões para Bug, Feature e Task
 ┃ ┗ 📂 workflows           # CI/CD com GitHub Actions para Pytest
 ┣ 📂 Colab                 # Notebooks e scripts adaptados para execução no Google Colab
 ┣ 📂 data
 ┃ ┣ 📂 experiments         # Saídas geradas (.csv) com resultados de desempenho
 ┃ ┣ 📂 processed           # Amostra unificada (scania_amostra_10k.csv) gerada pelo DuckDB
 ┃ ┗ 📂 raw                 # Arquivos brutos (ignorados no git), sincronizados via Hugging Face Hub
 ┣ 📂 docs                  # Relatórios, diagramas de classes e artefatos de defesa
 ┣ 📂 notebooks             # Exploração de dados (EDA) e plotagem de gráficos finais
 ┣ 📂 src                   # Núcleo do sistema OO
 ┃ ┣ 📜 hub.py              # Script para pull/push de dados processados via Hugging Face
 ┃ ┣ 📜 ingestion.py        # Pipeline out-of-core com DuckDB (join, transformação textual e amostragem)
 ┃ ┣ 📜 domain.py           # Entidades (Registros) com encapsulamento rigoroso
 ┃ ┣ 📜 experiments.py      # Executor isolado para medição de tempos e comparações
 ┃ ┣ 📜 hashtable.py        # Tabela Hash própria com política de resolução de colisões
 ┃ ┣ 📜 repository.py       # Repositório central, gerenciamento de coleções e índices
 ┃ ┣ 📜 searching.py        # Algoritmos de busca (Binária, Sequencial, Indexada/Exponencial)
 ┃ ┗ 📜 sorting.py          # Algoritmos de ordenação (Merge/Quick Sort, Heapsort, Elementar)
 ┣ 📂 tests                 # Suíte de testes automatizados unitários e de integração
 ┃ ┣ 📜 test_domain.py
 ┃ ┗ 📜 test_algorithms.py
 ┣ 📜 .env                  # Variáveis de ambiente (HF_TOKEN) - Ignorado no controle de versão
 ┣ 📜 .gitignore
 ┣ 📜 README.md
 ┗ 📜 requirements.txt      # Dependências (pytest, pandas, matplotlib, duckdb, huggingface_hub)

```

## 🚀 Funcionalidades e Requisitos Técnicos

* **Ordenação (`src/sorting.py`):** Três algoritmos próprios (elementar, estrutural recursiva e Heapsort) operando sob uma interface comum.
* **Busca (`src/searching.py`):** Métodos sequencial, binário e método adicional avançado (indexada/exponencial) operando sobre os dados no repositório.
* **Tabela Hash (`src/hashtable.py`):** Estrutura própria encapsulando inserção, consulta, remoção e análise de fator de carga.
* **Experimentos (`src/experiments.py`):** Execução e comparação padronizada com `time.perf_counter_ns`, exportando configuração, tamanho de entrada, distribuição e repetições para `data/experiments/`.

## 🛠️ Como Reproduzir (Guia Rápido)

Para testar as funcionalidades pelo terminal:

**1. Clone o repositório e acesse a pasta:**

```bash
git clone [https://github.com/LeandroLDA/projeto_final_disciplina_algoritmos_para_ciencia_de_dados.git](https://github.com/LeandroLDA/projeto_final_disciplina_algoritmos_para_ciencia_de_dados.git)
cd projeto_final_disciplina_algoritmos_para_ciencia_de_dados

```

**2. Crie e ative o ambiente virtual (Recomendado):**

```bash
python -m venv .venv
source .venv/bin/activate      # Linux/macOS
# ou
.venv\Scripts\Activate.ps1      # Windows (PowerShell)

```

**3. Instale as dependências:**

```bash
pip install -r requirements.txt

```

**4. Sincronize a base de dados processada (via Hugging Face):**

```bash
python -m src.hub

```

> *Nota:* A base original pesa ~1,1 GB e não é versionada no Git. O script conecta-se ao repositório público `algoritmos-mecai-usp` e baixa a estrutura processada para uso offline na pasta `data/processed/`.

**5. Execute os testes unitários de consistência:**

```bash
pytest tests/

```

**6. Rode o executor de experimentos:**

```bash
python -m src.experiments

```
## 🛠️ Como Reproduzir se já possui a versão descompactada (Guia Rápido)

Para testar as funcionalidades pelo terminal, sem depender de extensões de editores:

### 1. Instale as dependências

```bash
pip install -r requirements.txt
```

### 2. Rode o executor de experimentos

```bash
python -m src.main
```

### 3. Execute os testes unitários de consistência

```bash
python -m pytest tests -v
```

### 4. Salve os testes unitários de consistência

```bash
python -m pytest tests -v > data/experiments/06_testes.txt
```
---

Projeto acadêmico desenvolvido em cumprimento aos requisitos da disciplina do MECAI / ICMC-USP. As referências bibliográficas completas e a documentação técnica encontram-se na pasta `docs/`.

```
