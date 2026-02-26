import gspread
from oauth2client.service_account import ServiceAccountCredentials

SCOPE = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

SHEET_ID = "1pzu1RQThLM8_6TrsrwORh5RB2nriEwGL4x3PljE0BLo"

creds = ServiceAccountCredentials.from_json_keyfile_name(
    "service_account.json", SCOPE
)

client = gspread.authorize(creds)

sheet = client.open_by_key(SHEET_ID)
print("SUCCESS:", sheet.title)
