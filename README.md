# Chocolate Sales — EDA e Dashboard

Estudo de vendas de chocolate com pipeline em Python, notebook de exploração e dashboard Streamlit.

## Estrutura

```
├── app.py                 # Dashboard Streamlit
├── data/                  # Dataset CSV
├── notebooks/01_eda.ipynb # Análise exploratória
├── src/                   # Módulos (I/O, limpeza, métricas, viz)
├── credentials/           # Credenciais Google (local, não versionadas)
└── outputs/               # Artefatos exportados
```

## Setup local

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements-dev.txt
```

## Dados principais (CSV)

Arquivo: `data/chocolate_sales_2.csv` (~3.282 linhas)

| Coluna (original) | Após limpeza   |
|-------------------|----------------|
| Sales Person      | sales_person   |
| Country           | country        |
| Product           | product        |
| Date              | date           |
| Amount            | amount         |
| Boxes Shipped     | boxes_shipped  |

```python
from src.config import DATA_DIR
from src.io import load_data
from src.cleaning import clean_sales_df

df = clean_sales_df(load_data(DATA_DIR / "chocolate_sales_2.csv"))
```

## Dashboard Streamlit

```bash
streamlit run app.py
```

Deploy (nuvem): use apenas `requirements.txt` (dependências mínimas).

## Google Sheets (opcional)

### 1. Google Cloud

1. Acesse [Google Cloud Console](https://console.cloud.google.com/).
2. Crie ou selecione um projeto.
3. Ative as APIs **Google Sheets API** e **Google Drive API**.
4. **IAM → Contas de serviço** → criar conta → **Chaves** → **Adicionar chave** → JSON.
5. Salve o arquivo como:

   `credentials/api_google_credentials.json`

   (use o template `credentials/api_google_credentials.json.example` como referência de estrutura)

### 2. Compartilhar a planilha

Na planilha desejada, compartilhe com o e-mail da service account (`client_email` do JSON) como **Leitor**.

### 3. Configurar o projeto

Em `src/config.py`:

- `SHEET_ID` — ID da planilha (trecho da URL entre `/d/` e `/edit`)
- `CREDENTIALS_PATH` — já aponta para `credentials/api_google_credentials.json`

### 4. Uso no notebook

```python
from src.config import SHEET_ID, CREDENTIALS_PATH
from src.io import load_google_sheet

df_sheet = load_google_sheet(
    sheet_id=SHEET_ID,
    worksheet_name="Operações",
    credentials_path=CREDENTIALS_PATH,
)
```

### Erro `Invalid JWT Signature`

A chave privada no JSON não é mais válida no Google. Gere uma **nova chave** no Console, substitua o arquivo local e **revogue a chave antiga**. Se o JSON já foi commitado no Git, trate a chave como comprometida.

## Segurança

- **Nunca** commite `credentials/*.json` (exceto `*.example.json`).
- Se credenciais vazaram no repositório remoto: revogue a chave, gere outra e considere limpar o histórico do Git.

Para parar de rastrear arquivos já commitados (sem apagar do disco):

```bash
git rm -r --cached credentials/api_google_credentials.json .venv src/__pycache__
```

Depois faça um commit com a nova `.gitignore`.

## Repositório

https://github.com/DevCodebi/chocolate_sales_dashboard
