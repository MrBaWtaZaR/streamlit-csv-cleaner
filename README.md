# 🧽 Simple CSV Cleaner (with Fuzzy Match)

This is a portfolio project that demonstrates a simple web application for data cleaning, built with Streamlit, Pandas, and FuzzyWuzzy.

---

### 🇬🇧 English Version

#### What it does
A simple tool where users can upload a CSV file to perform two main cleaning actions:
1.  **Remove Duplicates:** Automatically removes all duplicate rows.
2.  **Fuzzy Match Correction:** Allows the user to correct misspellings in a specific column by comparing it against a "master list" of correct values.

#### Features
-   **File Upload:** Accepts `.csv` files.
-   **Data Preview:** Shows the first 5 rows of the original and cleaned data.
-   **Duplicate Removal:** Cleans the data by dropping duplicate entries.
-   **Fuzzy Match Correction (Optional):**
    -   Select which column to correct.
    -   Provide a "master list" of correct values.
    -   Set a confidence threshold (e.g., 80%) to avoid incorrect changes.
-   **Download:** Download the cleaned CSV file.

#### Technologies Used
-   **[Streamlit](https://streamlit.io/):** For the web interface.
-   **[Pandas](https://pandas.pydata.org/):** For data manipulation (reading CSV, dropping duplicates).
-   **[FuzzyWuzzy](https://github.com/seatgeek/fuzzywuzzy):** For fuzzy string matching (the correction logic).

---

<details>
  <summary>🇧🇷 Ver versão em Português</summary>
  
  ### 🇧🇷 Versão em Português

  #### O que o projeto faz
  Uma ferramenta simples onde usuários podem carregar um arquivo CSV para realizar duas ações principais de limpeza:
  1.  **Remover Duplicatas:** Remove automaticamente todas as linhas duplicadas.
  2.  **Correção por Aproximação (Fuzzy Match):** Permite ao usuário corrigir erros de digitação em uma coluna específica, comparando-a com uma "lista mestra" de valores corretos.

  #### Funcionalidades
  -   **Upload de Arquivo:** Aceita arquivos `.csv`.
  -   **Pré-visualização:** Mostra as 5 primeiras linhas dos dados originais e dos dados limpos.
  -   **Remoção de Duplicatas:** Limpa os dados removendo linhas idênticas.
  -   **Correção por Aproximação (Opcional):**
      -   Seleciona qual coluna corrigir.
      -   Fornece uma "lista mestra" de valores corretos.
      -   Define um nível de confiança (ex: 80%) para evitar correções indesejadas.
  -   **Download:** Baixa o arquivo CSV limpo.

  #### Tecnologias Utilizadas
  -   **[Streamlit](https://streamlit.io/):** Para a interface web.
  -   **[Pandas](https://pandas.pydata.org/):** Para manipulação de dados (ler CSV, remover duplicatas).
  -   **[FuzzyWuzzy](https://github.com/seatgeek/fuzzywuzzy):** Para a lógica de correção por aproximação (fuzzy matching).

</details>

---

### 🚀 How to Run Locally (Como Rodar Localmente)

1.  **Clone the repository:**
    ```bash
    git clone [URL_DO_SEU_REPO_AQUI]
    cd streamlit-csv-cleaner
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the Streamlit app:**
    ```bash
    streamlit run app_csv.py
    ```