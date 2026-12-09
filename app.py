import pandas as pd
import streamlit as st
from sklearn.linear_model import LinearRegression

st.set_page_config(page_title="Previsão de Preço de Pizzas", page_icon="🍕")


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

st.title("Prevendo o valor de uma pizza | Machine Learning!")
st.divider()

diametro = st.number_input(
    "Digite o diâmetro da pizza desejado (cm):",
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
