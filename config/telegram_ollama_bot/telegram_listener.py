from telegram.ext import Application, CallbackQueryHandler
from dotenv import load_dotenv
from config.gmail.get_gmail import (
    get_gmail_service, get_or_create_label, mark_as_phishing)
from config.telegram_ollama_bot.pending_approvals import remove_pending
import os

load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

service = get_gmail_service()
label_id = get_or_create_label(service, "Phishing")

async def button_handler(update, context):
    query = update.callback_query

    await query.answer()

    action, msg_id = query.data.split(":")

    if action == "phish":
        mark_as_phishing(service, msg_id, label_id)
        remove_pending(msg_id)

        await query.edit_message_text(
            f"Email {msg_id} moved to phishing."
        )

    elif action == "safe":
        remove_pending(msg_id)

        await query.edit_message_text(
            f"Email {msg_id} marked safe."
        )

app = Application.builder().token(TOKEN).build()

app.add_handler(
    CallbackQueryHandler(
        button_handler
    )
)

app.run_polling()