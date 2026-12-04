from telegram.ext import Application, CallbackQueryHandler
from dotenv import load_dotenv
from config.gmail.get_gmail import (
    get_gmail_service, get_or_create_label, mark_as_phishing,
    mark_as_read)
from config.telegram_ollama_bot.pending_approvals import remove_pending
import os

load_dotenv()

# Used to check that the listener is running correctly
print("Listening for Telegram...")

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

service = get_gmail_service()
label_id = get_or_create_label(service, "Phishing")

async def button_handler(update, context):
    query = update.callback_query

    await query.answer()

    action, msg_id = query.data.split(":")

    if action == "phish":
        mark_as_phishing(service, msg_id, label_id)
        mark_as_read(service, msg_id)
        remove_pending(msg_id)

        await context.bot.send_message(
            chat_id=query.message.chat_id,
            text=f"Email moved to phishing."
        )

        await query.edit_message_reply_markup(
            reply_markup=None
        )

    elif action == "safe":
        remove_pending(msg_id)

        await context.bot.send_message(
            chat_id=query.message.chat_id,
            text=f"Email  marked as safe."
        )

        await query.edit_message_reply_markup(
            reply_markup=None
        )

app = Application.builder().token(TOKEN).build()

app.add_handler(
    CallbackQueryHandler(
        button_handler
    )
)

app.run_polling()