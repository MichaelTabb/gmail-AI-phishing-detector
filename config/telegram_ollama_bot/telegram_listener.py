from telegram.ext import Application, CallbackQueryHandler, CommandHandler
from telegram.constants import ParseMode
from dotenv import load_dotenv
from config.gmail.get_gmail import (
    get_gmail_service, get_or_create_label, mark_as_phishing,
    mark_as_read)
from config.telegram_ollama_bot.pending_approvals import load_pending, remove_pending
from config.gmail.email_storage import load_file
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

# Command to show the user what commands they can use
async def help_command(update, context):
    await update.message.reply_text(
        "*Here is a list of commands:*\n\n"
        "/pending - Show the current pending approvals\n"
        "/stats - Show the email scanning statistics\n"
        "/latest - Show the latest scanned email",
        parse_mode = ParseMode.MARKDOWN
    )

# Command to show the user the pending approvals
async def pending_command(update, context):
    # Load the pending_approvals.json file and count how many is in it
    pending = load_pending()
    count = len(pending)

    # If there are no pending emails
    if count == 0:
        await update.message.reply_text(
            "No pending approvals."
        )

        return

    # If there are pending emails
    message = (f"*Pending Approvals*: {count}\n\n")

    for email in pending.items():
        message += (
            f"Subject: {email['subject']}\n"
            f"Sender: {email['sender']}\n\n"
        )

    await update.message.reply_text(
        message,
        parse_mode = ParseMode.MARKDOWN
    )

# Command to show the user the overall stats
async def stats_command(update, context):
    # Load the email_storage.json file
    file = load_file()
    total = len(file)
    phishing = 0
    safe = 0
    confidence_total = 0

    # For each entry, get the confidence score and the decision
    for email in file.values():
        confidence_total += (int(email["confidence"]))

        if (email["decision"] == "Phishing"):
            phishing += 1
        else:
            safe += 1

    average_confidence = 0

    if total > 0:
        average_confidence = int(round(confidence_total / total, 2))

    await update.message.reply_text(
        "*Email Statistics:*\n\n"
        f"Emails Scanned: {total}\n"
        f"Phishing: {phishing}\n"
        f"Safe: {safe}\n"
        f"Average Confidence: {average_confidence}%",
        parse_mode = ParseMode.MARKDOWN
    )

# Command to show the user the latest 
async def latest_command(update, context):
    # Load the email_storage.json file
    file = load_file()
    latest = list(file.values())[-1]

    await update.message.reply_text(
        f"*Latest Analysis*\n\n"
        f"Sender: {latest['sender']}\n\n"
        f"Subject: {latest['subject']}\n\n"
        f"Decision: {latest['decision']}\n"
        f"Confidence: {latest['confidence']}%",
        parse_mode = ParseMode.MARKDOWN
    )

app = Application.builder().token(TOKEN).build()

# Handler for the button presses
app.add_handler(
    CallbackQueryHandler(
        button_handler
    )
)

# Handler for the help command
app.add_handler(
    CommandHandler(
        "help",
        help_command
    )
)

# Handler for the pending command
app.add_handler(
    CommandHandler(
        "pending",
        pending_command
    )
)

# Handler for the stats command
app.add_handler(
    CommandHandler(
        "stats",
        stats_command
    )
)

# Handler for the stats command
app.add_handler(
    CommandHandler(
        "latest",
        latest_command
    )
)

app.run_polling()