import gspread
from google.oauth2.service_account import Credentials

class SheetReader:
    def __init__(self, credentials_path, sheet_name):
        self.scopes = [
            "https://www.googleapis.com/auth/spreadsheets.readonly",
            "https://www.googleapis.com/auth/drive.readonly"
        ]
        self.credentials = Credentials.from_service_account_file(
            credentials_path, scopes=self.scopes
        )
        self.client = gspread.authorize(self.credentials)
        self.sheet_name = sheet_name

    def get_emails(self, column_name="email"):
        try:
            sheet = self.client.open(self.sheet_name).sheet1
            records = sheet.get_all_records()
            emails = [row[column_name] for row in records if column_name in row and row[column_name]]
            return emails
        except Exception as e:
            print(f"Error reading sheet: {e}")
            raise e
