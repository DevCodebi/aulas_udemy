from pathlib import Path

# raiz do projeto
PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_DIR = PROJECT_ROOT / "data"
OUTPUT_DIR = PROJECT_ROOT / "outputs"
NOTEBOOKS_DIR = PROJECT_ROOT / "notebooks"

# credenciais Google (service account)
CREDENTIALS_PATH = PROJECT_ROOT / "credentials" / "chave_api_google.json"

# Google Sheets
SHEET_ID = "1IdJH7ZP7hlmwWEFAnQtqq-Tz_Mq-47slWqi2j-VjLvU"

SHEETS_SCOPES_READ = ["https://www.googleapis.com/auth/spreadsheets.readonly"]
SHEETS_SCOPES_WRITE = ["https://www.googleapis.com/auth/spreadsheets"]
