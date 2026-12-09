# 🍕 Projeto ML Pizzas — Previsão de Preços com Machine Learning

Aplicação web interativa desenvolvida em **Python** que utiliza um modelo de **Regressão Linear** para estimar o preço de uma pizza com base no seu diâmetro (em centímetros).

---

## 📋 Sobre o Projeto

O objetivo deste projeto é demonstrar, de forma prática e visual, o fluxo completo de um problema simples de Aprendizado de Máquina (*Machine Learning*):

1. Leitura e estruturação dos dados históricos (`pizzas.csv`).
2. Análise exploratória e visualização gráfica da relação linear entre diâmetro e preço.
3. Treinamento de um modelo de Regressão Linear Simples ($y = \beta_0 + \beta_1 x$).
4. Disponibilização do modelo numa interface web interativa para previsões em tempo real.

---

## 🛠️ Tecnologias Utilizadas

* **Python 3.12+** — Linguagem principal do projeto.
* **Pandas** — Manipulação e leitura do conjunto de dados (`pizzas.csv`).
* **Scikit-learn** — Criação e treinamento do modelo `LinearRegression`.
* **Matplotlib** — Exploração visual e geração de gráficos de dispersão.
* **Streamlit** — Construção da interface web interativa.
* **Poetry** — Gestão de dependências e ambientes virtuais.

---

## 📁 Estrutura do Repositório

```text
projeto-ml-pizzas/
├── app.py               # Aplicação web em Streamlit
├── pizzas.csv           # Conjunto de dados (diâmetro x preço)
├── pyproject.toml       # Configuração do projeto e dependências (Poetry)
├── poetry.lock          # Versões exatas das dependências instaladas
├── README.md            # Documentação geral do projeto
└── README_EXECUCAO.md   # Guia passo a passo de instalação e execução
```

---

## 🚀 Como Executar

Para instruções detalhadas de instalação (via **Poetry** ou **pip**) e execução da aplicação, consulte o guia em [`README_EXECUCAO.md`](./README_EXECUCAO.md).