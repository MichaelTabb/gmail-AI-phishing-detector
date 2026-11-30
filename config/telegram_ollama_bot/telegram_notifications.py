from dotenv import load_dotenv
import os

from telegram import (
    InlineKeyboardButton,
    InlineKeyboardMarkup
)
from telegram import Bot

load_dotenv()

async def send_telegram_message(formatted_data, msg_id):
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")

    keyboard = [[
        InlineKeyboardButton(
            "Move To Phishing",
            callback_data=f"phish:{msg_id}"
        ),
        InlineKeyboardButton(
            "Mark Safe",
            callback_data=f"safe:{msg_id}"
        )
    ]]

    bot = Bot(token)

    await bot.send_message(
        chat_id=chat_id,
        text=formatted_data,
        reply_markup=InlineKeyboardMarkup(keyboard)
    )