from collections import Counter
from pathlib import Path

import gspread
import pandas as pd
from google.auth.exceptions import RefreshError
from google.oauth2.service_account import Credentials
from gspread.exceptions import GSpreadException

from src.config import SHEETS_SCOPES_READ

# --- Arquivos locais ---


def load_data(path: str | Path) -> pd.DataFrame:
    path = Path(path)
    suffix = path.suffix.lower()

    if suffix == ".csv":
        return pd.read_csv(path)
    if suffix in [".xlsx", ".xls"]:
        return pd.read_excel(path)
    if suffix == ".parquet":
        return pd.read_parquet(path)

    raise ValueError(f"Formato não suportado: {suffix}")


# --- Google Sheets ---


def _get_gspread_client(
    credentials_path: str | Path,
    scopes: list[str] | None = None,
) -> gspread.Client:
    credentials_path = Path(credentials_path)
    if not credentials_path.is_file():
        raise FileNotFoundError(
            f"Credenciais não encontradas: {credentials_path}\n"
            "Configure credentials/chave_api_google.json (veja README.md)."
        )

    if scopes is None:
        scopes = SHEETS_SCOPES_READ

    try:
        creds = Credentials.from_service_account_file(
            str(credentials_path),
            scopes=scopes,
        )
        return gspread.authorize(creds)
    except RefreshError as exc:
        if "invalid_grant" in str(exc).lower() or "jwt" in str(exc).lower():
            raise RefreshError(
                "Falha na autenticação Google: chave da service account inválida ou revogada. "
                "Gere uma nova chave JSON no Google Cloud Console e substitua o arquivo de credenciais."
            ) from exc
        raise


def _unique_headers(headers: list[str]) -> list[str]:
    counts: Counter[str] = Counter()
    result: list[str] = []
    for header in headers:
        name = (header or "coluna").strip() or "coluna"
        if counts[name]:
            result.append(f"{name}_{counts[name]}")
        else:
            result.append(name)
        counts[name] += 1
    return result


def _worksheet_to_dataframe(worksheet: gspread.Worksheet) -> pd.DataFrame:
    try:
        return pd.DataFrame(worksheet.get_all_records())
    except GSpreadException as exc:
        if "duplicates" not in str(exc).lower():
            raise

    values = worksheet.get_all_values()
    if not values:
        return pd.DataFrame()

    headers = _unique_headers(values[0])
    return pd.DataFrame(values[1:], columns=headers)


def load_google_sheet(
    sheet_id: str,
    worksheet_name: str,
    credentials_path: str | Path,
    scopes: list[str] | None = None,
) -> pd.DataFrame:
    """Lê uma aba da planilha e retorna um DataFrame."""
    client = _get_gspread_client(credentials_path, scopes=scopes)
    spreadsheet = client.open_by_key(sheet_id)
    worksheet = spreadsheet.worksheet(worksheet_name)
    return _worksheet_to_dataframe(worksheet)


def load_all_google_worksheets(
    sheet_id: str,
    credentials_path: str | Path,
    scopes: list[str] | None = None,
) -> dict[str, pd.DataFrame]:
    """Lê todas as abas da planilha. Chave = nome da aba, valor = DataFrame."""
    client = _get_gspread_client(credentials_path, scopes=scopes)
    spreadsheet = client.open_by_key(sheet_id)

    return {
        worksheet.title: _worksheet_to_dataframe(worksheet)
        for worksheet in spreadsheet.worksheets()
    }
