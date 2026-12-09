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

with st.sidebar:
    st.header("ℹ️ Como funciona")
    st.markdown(
        """
        Esta aplicação utiliza **Aprendizado de Máquina** para estimar o valor de uma pizza com base no seu **diâmetro (cm)**:

        1. **Dados históricos:** o modelo é treinado a partir do ficheiro `pizzas.csv`, que relaciona tamanhos e preços de pizzas.
        2. **Regressão Linear:** o algoritmo `LinearRegression` (do `scikit-learn`) encontra uma reta que resume a tendência entre o diâmetro e o preço.
        3. **Previsão:** ao inserir um diâmetro na área principal, o modelo calcula o preço estimado para esse tamanho.
        """
    )
    st.divider()
    st.caption("Base de dados utilizada no treino:")
    st.dataframe(df, width="stretch", hide_index=True)

st.title("Prevendo o valor de uma pizza | Aprendizado de máquina!")
st.divider()

diametro = st.number_input(
    "Digite o diâmetro da pizza desejada (cm):",
    min_value=0.0,
    step=1.0,
    value=None,
    placeholder="Ex.: 30",
)

if diametro is not None and diametro > 0:
    entrada = pd.DataFrame({"diametro": [diametro]})
    preco_previsto = float(modelo.predict(entrada)[0][0])
    st.success(
        f"O valor previsto para uma pizza com diâmetro de {diametro:.2f} cm é de R$ {preco_previsto:.2f}"
    )
    st.balloons()