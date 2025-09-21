import streamlit as st
import pandas as pd

# Inicializa sessão
if "dados" not in st.session_state:
    st.session_state["dados"] = []

st.title("Beer Game - Registro de Dados")

# Seleção de modo
modo = st.sidebar.selectbox("Selecione o modo", ["Jogador", "Instrutor"])

if modo == "Jogador":
    st.header("Registro de rodada")

    grupo = st.text_input("Nome do grupo")
    posicao = st.selectbox("Posição na cadeia", ["Varejista", "Atacadista", "Distribuidor", "Fábrica"])
    semana = st.number_input("Semana", min_value=1, step=1)

    pedido_recebido = st.number_input("Pedido Recebido", min_value=0, step=1)
    pedido_atendido = st.number_input("Pedido Atendido", min_value=0, step=1)
    estoque_inicial = st.number_input("Estoque Inicial", step=1)
    pedido_realizado = st.number_input("Pedido Realizado", min_value=0, step=1)
    chegada_fabrica = st.number_input("Chegada da Fábrica", min_value=0, step=1)
    estoque_final = st.number_input("Estoque Final", step=1)
    backlog = st.number_input("Backlog", step=1)
    custo_semana = st.number_input("Custo da Semana", step=1)
    custo_acumulado = st.number_input("Custo Acumulado", step=1)

    if st.button("Registrar rodada"):
        st.session_state["dados"].append({
            "Grupo": grupo,
            "Posição": posicao,
            "Semana": semana,
            "Pedido Recebido": pedido_recebido,
            "Pedido Atendido": pedido_atendido,
            "Estoque Inicial": estoque_inicial,
            "Pedido Realizado": pedido_realizado,
            "Chegada da Fábrica": chegada_fabrica,
            "Estoque Final": estoque_final,
            "Backlog": backlog,
            "Custo da Semana": custo_semana,
            "Custo Acumulado": custo_acumulado
        })
        st.success(f"Rodada da Semana {semana} registrada para o grupo {grupo} ({posicao}).")

elif modo == "Instrutor":
    senha = st.text_input("Senha do instrutor", type="password")
    if senha == "beer2025":  # senha definida pelo instrutor
        st.header("Resultados de todos os grupos")
        df = pd.DataFrame(st.session_state["dados"])

        if not df.empty:
            st.dataframe(df)

            # Resumo por grupo
            st.subheader("Resumo por Grupo")
            resumo = df.groupby("Grupo")[["Custo da Semana", "Custo Acumulado"]].sum()
            st.dataframe(resumo)

            # Exportação
            st.download_button(
                "Baixar dados em CSV",
                df.to_csv(index=False).encode("utf-8"),
                "beer_game.csv",
                "text/csv"
            )
        else:
            st.warning("Ainda não há dados registrados.")
    else:
        st.warning("Digite a senha correta para acessar os resultados.")
