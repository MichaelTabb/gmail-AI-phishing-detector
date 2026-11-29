from telegram import InlineKeyboardButton
from telegram import InlineKeyboardMarkup
from telegram.ext import Application, CallbackQueryHandler
from dotenv import load_dotenv
import os

load_dotenv()

# Store emails waiting for approval
pending_emails = {}

# Send the telegram message
async def send_telegram_message(
        formatted_data,
        message_id):

    keyboard = [[
        InlineKeyboardButton(
            "Move To Phishing",
            callback_data=f"phish:{message_id}"
        ),
        InlineKeyboardButton(
            "Safe Email",
            callback_data=f"safe:{message_id}"
        )
    ]]

    reply_markup = InlineKeyboardMarkup(
        keyboard
    )

    await app.bot.send_message(
        chat_id=os.getenv("TELEGRAM_CHAT_ID"),
        text=formatted_data,
        reply_markup=reply_markup
    )

