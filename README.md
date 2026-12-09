# 🍕 Projeto ML Pizzas — Previsão de Preços com Machine Learning

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://modelo-de-previsao-de-preco-cypmvipscgqz5zxf7ebqmx.streamlit.app/)
![Python](https://img.shields.io/badge/Python-3.12%2B-blue?logo=python&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?logo=scikit-learn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)

Aplicação web interativa desenvolvida em **Python** que utiliza um modelo de **Regressão Linear** para estimar o preço de uma pizza com base no seu diâmetro (em centímetros).

👉 **[Acesse a aplicação online no Streamlit](https://modelo-de-previsao-de-preco-cypmvipscgqz5zxf7ebqmx.streamlit.app/)**

![Preview da Aplicação](preview.png)

---

## 📋 Sobre o Projeto

O objetivo deste projeto é demonstrar, de forma prática e visual, o fluxo completo de um problema de Aprendizado de Máquina (*Machine Learning*):

1. Leitura e estruturação dos dados históricos (`pizzas.csv`).
2. Análise exploratória e visualização gráfica da relação linear entre diâmetro e preço.
3. Treinamento de um modelo de Regressão Linear Simples ($y = \beta_0 + \beta_1 x$).
4. Disponibilização do modelo numa interface web interativa com explicação passo a passo na barra lateral.

---

## 🛠️ Tecnologias Utilizadas

- **Python 3.12+** — Linguagem principal do projeto.
- **Pandas** — Manipulação e leitura do conjunto de dados (`pizzas.csv`).
- **Scikit-learn** — Criação e treinamento do modelo `LinearRegression`.
- **Matplotlib** — Exploração visual e geração de gráficos de dispersão.
- **Streamlit** — Construção e publicação da interface web interativa.

---

## 📁 Estrutura do Repositório

```text
Modelo-de-previsao-de-preco/
├── app.py               # Aplicação web em Streamlit
├── pizzas.csv           # Conjunto de dados (diâmetro x preço)
├── requirements.txt     # Dependências para execução e deploy
├── pyproject.toml       # Metadados e configuração do projeto
├── preview.png          # Captura de tela da aplicação
├── README.md            # Documentação geral do projeto
└── README_EXECUCAO.md   # Guia passo a passo de instalação e execução