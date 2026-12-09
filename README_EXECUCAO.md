# 🚀 Guia de Execução — Projeto ML Pizzas

Este documento explica como configurar o ambiente, instalar as dependências e executar a aplicação web localmente.

---

## ✅ Pré-requisitos

Antes de começar, certifique-se de ter instalado na sua máquina:

* **Python 3.12** ou superior (`python --version`)
* **Poetry** (recomendado) ou **pip**

---

## Opção 1: Executar com Poetry (Recomendado)

O projeto utiliza o `pyproject.toml` para gerir as dependências (`streamlit`, `pandas`, `scikit-learn` e `matplotlib`).

1. **Aceda à pasta do projeto:**
   ```bash
   cd projeto-ml-pizzas
   ```

2. **Instale as dependências do projeto:**
   ```bash
   poetry install
   ```

3. **Inicie a aplicação Streamlit dentro do ambiente virtual do Poetry:**
   ```bash
   poetry run streamlit run app.py
   ```

---

## Opção 2: Executar com `venv` e `pip`

Caso não utilize o Poetry, pode criar um ambiente virtual padrão do Python:

1. **Crie e ative o ambiente virtual:**
   * **Linux / macOS:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```
   * **Windows (PowerShell):**
     ```powershell
     python -m venv .venv
     .venv\Scripts\Activate.ps1
     ```

2. **Instale as bibliotecas necessárias:**
   ```bash
   pip install streamlit pandas scikit-learn matplotlib
   ```

3. **Execute a aplicação:**
   ```bash
   streamlit run app.py
   ```

---

## 🌐 Acessando a Aplicação

Após executar o comando do Streamlit, o terminal exibirá um endereço local (por padrão):

* **Local URL:** `http://localhost:8501`

Abra esse endereço no navegador (caso não abra automaticamente), digite o **diâmetro da pizza em centímetros** e pressione **Enter** para visualizar o preço estimado pelo modelo.

---

## ⚠️ Resolução Rápida de Problemas

* **`FileNotFoundError: [Errno 2] No such file or directory: 'pizzas.csv'`**: certifique-se de executar o comando `streamlit run app.py` a partir da raiz do projeto onde se encontra o ficheiro `pizzas.csv`.
* **Erro ao ler colunas `diametro` ou `preco`**: verifique se o ficheiro `pizzas.csv` contém o cabeçalho `diametro,preco` seguido dos pares numéricos separados por vírgula.