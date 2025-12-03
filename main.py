import os
import argparse
from sheet_reader import SheetReader
from email_sender import EmailSender

def main():
    parser = argparse.ArgumentParser(description="Send early bird discount coupons.")
    parser.add_argument("--sheet-name", required=True, help="Name of the Google Sheet")
    parser.add_argument("--credentials", required=True, help="Path to Google Service Account credentials JSON")
    parser.add_argument("--sender-email", required=True, help="Gmail address to send from")
    parser.add_argument("--sender-password", required=True, help="Gmail App Password")

    args = parser.parse_args()

    # Configuration
    subject = "【募資課程早鳥優惠】專屬折扣券"
    body_template = """親愛的學員您好，

感謝您關注我們的募資課程。為了感謝您的支持，我們特別為您準備了早鳥專屬折扣券。

您的折扣碼：EARLYBIRD2024

請在結帳時輸入此代碼以享有優惠。

期待在課程中見到您！

課程團隊 敬上"""

    try:
        # Initialize Sheet Reader
        reader = SheetReader(args.credentials, args.sheet_name)
        emails = reader.get_emails()

        if not emails:
            print("No emails found or failed to read sheet.")
            return

        print(f"Found {len(emails)} emails. Starting to send...")

        # Initialize Email Sender
        sender = EmailSender(args.sender_email, args.sender_password)

        # Send Emails
        success_count = 0
        for email in emails:
            if sender.send_email(email, subject, body_template):
                success_count += 1

        print(f"Finished. Successfully sent {success_count}/{len(emails)} emails.")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
