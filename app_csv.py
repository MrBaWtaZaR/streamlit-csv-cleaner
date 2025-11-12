import streamlit as st
import pandas as pd
from io import StringIO
from fuzzywuzzy import process # <-- 1. Importamos a biblioteca NOVA

# --- Configuração da Página ---
st.set_page_config(layout="centered", page_title="Simple CSV Cleaner")

# --- Título da Aplicação ---
st.title("🧽 Simple CSV Cleaner (com Fuzzy Match)")
st.markdown("Faça o upload do seu CSV para remover duplicatas. Opcionalmente, use a correção por aproximação.")

# --- Seção de Upload ---
uploaded_file = st.file_uploader("Escolha um arquivo CSV", type="csv")

if uploaded_file is not None:
    # Ler o CSV
    data = StringIO(uploaded_file.getvalue().decode('utf-8'))
    df = pd.read_csv(data)

    st.subheader("Dados Originais (Primeiras 5 linhas)")
    st.write(df.head())
    st.write(f"Número original de linhas: **{len(df)}**")
    
    # --- 1. Processamento (Remoção de Duplicatas) ---
    df_cleaned = df.drop_duplicates()
    
    st.write(f"Número de linhas após remover duplicatas: **{len(df_cleaned)}**")
    st.success(f"Removidas **{len(df) - len(df_cleaned)}** linhas duplicadas!")

    st.markdown("---")

    # --- 2. NOSSA NOVA SEÇÃO DE CORREÇÃO (FUZZY MATCH) ---
    colunas_de_texto = df_cleaned.select_dtypes(include=['object', 'string']).columns.tolist()

    st.subheader("🤖 Correção por Aproximação (Opcional)")
    enable_correction = st.checkbox("Ligar correção por aproximação")

    if enable_correction:
        if not colunas_de_texto:
            st.warning("Nenhuma coluna de texto encontrada para corrigir.")
        else:
            coluna_para_corrigir = st.selectbox(
                "Qual coluna você quer corrigir?",
                options = colunas_de_texto,
                help="Escolha a coluna com erros de digitação."
            )
            
            # --- 3. CAMPO PARA A "LISTA MESTRA" ---
            st.info(f"Cole os valores CORRETOS para a coluna '{coluna_para_corrigir}', um por linha.")
            lista_mestra_texto = st.text_area(
                "Lista de valores corretos",
                "Alice\nBob\nCarlos\nDavid\nSão Paulo\nRio de Janeiro\nBelo Horizonte\nRecife"
            )
            
            # Transforma o texto em uma lista
            lista_mestra = [item.strip() for item in lista_mestra_texto.split('\n') if item.strip()]

            # --- 4. SLIDER DE CONFIANÇA ---
            limite_confianca = st.slider(
                "Nível de confiança mínimo para corrigir (%)", 
                0, 100, 80,
                help="O programa só corrigirá se a palavra errada for pelo menos X% parecida com a palavra correta."
            )

            if st.button("Corrigir com Fuzzy Match") and lista_mestra:
                progress_bar = st.progress(0, text="Corrigindo... 0%")
                
                # --- 5. FUNÇÃO DE CORREÇÃO ATUALIZADA ---
                def corrigir_com_fuzzy(valor_errado, lista_correta):
                    if not isinstance(valor_errado, str):
                        return valor_errado
                    
                    # Encontra o melhor "match" na lista mestra
                    # Retorna (palavra_correta, score)
                    match, score = process.extractOne(valor_errado, lista_correta)
                    
                    # Só corrige se o score for maior que o limite
                    if score >= limite_confianca:
                        return match # Retorna a palavra correta
                    else:
                        return valor_errado # Mantém a original
                # --- FIM DA FUNÇÃO ---

                total_rows = len(df_cleaned)
                corrected_column_data = []

                for i, row_text in enumerate(df_cleaned[coluna_para_corrigir]):
                    corrected_column_data.append(corrigir_com_fuzzy(row_text, lista_mestra))
                    percent_complete = (i + 1) / total_rows
                    progress_bar.progress(percent_complete, text=f"Corrigindo... {int(percent_complete * 100)}%")

                df_cleaned[coluna_para_corrigir] = corrected_column_data
                progress_bar.empty() 
                
                st.success(f"Coluna '{coluna_para_corrigir}' corrigida com sucesso!")
                st.subheader("Dados após correção (Primeiras 5 linhas)")
                st.write(df_cleaned.head())
            elif not lista_mestra:
                st.warning("Por favor, preencha a lista de valores corretos.")

    st.markdown("---")
    csv_string = df_cleaned.to_csv(index=False)
    
    st.download_button(
        label="Download CSV Limpo",
        data=csv_string,
        file_name="cleaned_data_com_ia.csv",
        mime="text/csv",
    )

else:
    st.info("Por favor, faça o upload de um arquivo CSV para começar.")