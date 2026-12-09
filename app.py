import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
from sklearn.linear_model import LinearRegression

st.set_page_config(
    page_title="Previsão de Preço de Pizzas",
    page_icon="🍕",
    layout="wide",
)


@st.cache_data
def carregar_dados(caminho: str) -> pd.DataFrame:
    return pd.read_csv(caminho)


@st.cache_resource
def treinar_modelo(df: pd.DataFrame) -> LinearRegression:
    modelo = LinearRegression()
    X = df[["diametro"]]
    y = df[["preco"]]
    modelo.fit(X, y)
    return modelo


df = carregar_dados("pizzas.csv")
modelo = treinar_modelo(df)

# Cálculos técnicos do modelo (Passo 2)
coeficiente = float(modelo.coef_[0][0])
intercepto = float(modelo.intercept_[0])
r2 = float(modelo.score(df[["diametro"]], df[["preco"]]))
min_diam = float(df["diametro"].min())
max_diam = float(df["diametro"].max())

with st.sidebar:
    st.header("ℹ️ Como funciona")
    st.markdown(
        """
        Esta aplicação utiliza **Aprendizado de Máquina** para estimar o valor de uma pizza com base no seu **diâmetro (cm)**:

        1. **Dados históricos:** o modelo é treinado a partir do arquivo `pizzas.csv`.
        2. **Regressão Linear:** encontra a reta que melhor representa a relação entre tamanho e preço.
        3. **Previsão:** calcula o preço estimado para o diâmetro informado.
        """
    )
    st.divider()
    st.subheader("📊 Métricas do Modelo")
    col_m1, col_m2 = st.columns(2)
    col_m1.metric("Acurácia (R²)", f"{r2:.2%}")
    col_m2.metric("R$ por cm", f"R$ {coeficiente:.2f}")
    st.latex(rf"\text{{Preço}} = {intercepto:.2f} + {coeficiente:.2f} \times \text{{Diâmetro}}")

    st.divider()
    st.caption("Base de dados utilizada no treino:")
    st.dataframe(df, width="stretch", hide_index=True)

st.title("Prevendo o valor de uma pizza | Aprendizado de máquina! 🍕")
st.divider()

col_input, col_grafico = st.columns([1, 1.3], gap="large")

with col_input:
    diametro = st.number_input(
        "Digite o diâmetro da pizza desejada (cm):",
        min_value=0.0,
        step=1.0,
        value=None,
        placeholder=f"Ex.: 30 (base entre {min_diam:.0f} e {max_diam:.0f} cm)",
    )

    preco_previsto = None
    if diametro is not None and diametro > 0:
        entrada = pd.DataFrame({"diametro": [diametro]})
        preco_previsto = float(modelo.predict(entrada)[0][0])

        st.success(
            f"O valor previsto para uma pizza de **{diametro:.2f} cm** é de **R$ {preco_previsto:.2f}**"
        )

        # Passo 3: Aviso de extrapolação
        if diametro < min_diam or diametro > max_diam:
            st.warning(
                f"⚠️ **Atenção (Extrapolação):** O diâmetro informado ({diametro:.0f} cm) está fora da faixa "
                f"de treino ({min_diam:.0f} cm a {max_diam:.0f} cm). Em Regressão Linear, previsões muito "
                "distantes dos dados conhecidos podem perder precisão."
            )
        else:
            st.balloons()

with col_grafico:
    # Passo 1: Gráfico da Regressão Linear
    st.subheader("📈 Relação Diâmetro × Preço")
    fig, ax = plt.subplots(figsize=(7, 4.2))
    fig.patch.set_alpha(0.0)
    ax.set_facecolor("#0e1117")

    # Pontos reais do CSV
    ax.scatter(df["diametro"], df["preco"], color="#4da6ff", s=65, label="Dados reais (pizzas.csv)", zorder=3)

    # Reta de regressão
    x_min_plot = min(min_diam, diametro) if (diametro and diametro > 0) else min_diam
    x_max_plot = max(max_diam, diametro) if (diametro and diametro > 0) else max_diam
    x_linha = np.linspace(x_min_plot - 2, x_max_plot + 2, 100).reshape(-1, 1)
    y_linha = modelo.predict(pd.DataFrame(x_linha, columns=["diametro"]))
    ax.plot(x_linha, y_linha, color="#ff4b4b", linestyle="--", linewidth=2, label="Reta de Regressão")

    # Destaque do ponto previsto pelo usuário
    if preco_previsto is not None:
        ax.scatter(
            [diametro],
            [preco_previsto],
            color="#00e676",
            edgecolor="white",
            linewidth=1.5,
            s=140,
            label=f"Sua previsão ({diametro:.0f} cm → R$ {preco_previsto:.2f})",
            zorder=4,
        )

    ax.set_xlabel("Diâmetro (cm)", color="white")
    ax.set_ylabel("Preço (R$)", color="white")
    ax.tick_params(colors="white")
    for spine in ax.spines.values():
        spine.set_color("#444444")
    ax.grid(True, linestyle=":", alpha=0.25, color="white")
    ax.legend(facecolor="#1e2129", edgecolor="#444444", labelcolor="white")

    st.pyplot(fig)