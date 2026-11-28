from dotenv import load_dotenv
import requests
import os

load_dotenv()

# Send a Telegram message if the email is classified as a phishing email
def send_telegram_message(formatted_data):
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")
    url = f"https://api.telegram.org/bot{token}/sendMessage?chat_id={chat_id}&text={formatted_data}"
    print(requests.get(url).json()) # this sends the message