
import os
from dotenv import load_dotenv
from integrations.google_sheets import sheets_service

load_dotenv()

SHEET_ID = os.getenv("FORM_RESPONSES_SHEET_ID")

if not SHEET_ID:
    raise ValueError("FORM_RESPONSES_SHEET_ID not found in .env")

response = (
    sheets_service.spreadsheets()
    .values()
    .get(
        spreadsheetId=SHEET_ID,
        range="'Form Responses 1'!A1:H5"
    )
    .execute()
)

rows = response.get("values", [])

print("\nGoogle Form spreadsheet connection successful!")
print("\nForm headers:")

if rows:
    for header in rows[0]:
        print("-", header)
else:
    print("No rows found.")

print("\nExisting submissions:", max(len(rows) - 1, 0))
