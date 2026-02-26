import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime

SCOPE = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

SPREADSHEET_NAME = "llm_chat_logs"

def connect_sheet():
    creds = ServiceAccountCredentials.from_json_keyfile_name(
        "service_account.json", SCOPE
    )
    client = gspread.authorize(creds)

    # Try to open, otherwise CREATE
    try:
        sheet = client.open(SPREADSHEET_NAME).sheet1
    except gspread.SpreadsheetNotFound:
        sheet = client.create(SPREADSHEET_NAME).sheet1
        sheet.append_row(["timestamp", "session_id", "role", "message"])

    return sheet


def save_message(sheet, session_id, role, message):
    sheet.append_row([
        datetime.utcnow().isoformat(),
        session_id,
        role,
        message
    ])
