import unittest
from unittest.mock import MagicMock, patch
from sheet_reader import SheetReader
from email_sender import EmailSender

class TestNotificationService(unittest.TestCase):

    @patch("sheet_reader.gspread.authorize")
    @patch("sheet_reader.Credentials.from_service_account_file")
    def test_sheet_reader(self, mock_creds, mock_authorize):
        # Mock Google Sheet structure
        mock_client = MagicMock()
        mock_sheet = MagicMock()
        mock_worksheet = MagicMock()

        mock_authorize.return_value = mock_client
        mock_client.open.return_value = mock_sheet
        mock_sheet.sheet1 = mock_worksheet

        # Mock data
        mock_worksheet.get_all_records.return_value = [
            {"email": "test1@example.com", "name": "Test 1"},
            {"email": "test2@example.com", "name": "Test 2"},
            {"name": "No Email"}
        ]

        reader = SheetReader("dummy_creds.json", "Test Sheet")
        emails = reader.get_emails()

        self.assertEqual(emails, ["test1@example.com", "test2@example.com"])
        mock_client.open.assert_called_with("Test Sheet")

    @patch("smtplib.SMTP")
    def test_email_sender(self, mock_smtp):
        # Mock SMTP server
        mock_server = MagicMock()
        mock_smtp.return_value.__enter__.return_value = mock_server

        sender = EmailSender("sender@example.com", "password")
        result = sender.send_email("recipient@example.com", "Subject", "Body")

        self.assertTrue(result)
        mock_server.starttls.assert_called_once()
        mock_server.login.assert_called_with("sender@example.com", "password")
        mock_server.send_message.assert_called()

    @patch("smtplib.SMTP")
    def test_email_sender_failure(self, mock_smtp):
        # Mock SMTP exception
        mock_smtp.return_value.__enter__.side_effect = Exception("SMTP Error")

        sender = EmailSender("sender@example.com", "password")
        result = sender.send_email("recipient@example.com", "Subject", "Body")

        self.assertFalse(result)

if __name__ == "__main__":
    unittest.main()
