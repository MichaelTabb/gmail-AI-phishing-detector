from config.gmail.get_gmail import (
    get_gmail_service, get_message_text, get_unread_messages,
    get_or_create_label, mark_as_phishing, mark_as_read)
from config.telegram_ollama_bot.ollama import (
    get_user_prompt, get_bot_prompt, get_bot_response)
from config.telegram_ollama_bot.telegram_notifications import send_telegram_message
from config.telegram_ollama_bot.pending_approvals import add_pending
from config.gmail.email_storage import add_email, load_file
import asyncio

# Used to get gmail service, messages and labels
def get_gmail_data():
    service = get_gmail_service()
    unread_messages = get_unread_messages(service)
    phishing_label_id = get_or_create_label(service, "Phishing")
    
    return service, unread_messages, phishing_label_id

# RUN PROGRAM
gmail_data = get_gmail_data()

if not gmail_data[1]: # If there are no unread emails
    quit()
else:
    # Loop through each email
    for msg in gmail_data[1]:
        # Load the email storage JSON file
        email_storage = set(load_file())

        # If the email has already been stored
        if msg["id"] in email_storage:
        # If the decision is phishing, then move the message
            if email_storage[msg["id"]]["decision"] == "Phishing":
                mark_as_phishing(gmail_data[0], msg["id"], gmail_data[2])
                mark_as_read(gmail_data[0], msg["id"])

        # If the email has not been saved
        else:
            # Gather data and send to LLM
            email = get_message_text(gmail_data[0], msg["id"])
            userPrompt = get_user_prompt(email)
            botPrompt = get_bot_prompt(userPrompt)
            response_data = get_bot_response(botPrompt)
            # Add the email to the JSON storage file
            add_email(
                msg["id"],
                email["From"],
                email["Subject"],
                response_data[0]["confidence"],
                response_data[0]["decision"]
            )

            # If the LLM's confidence is >= 90, automatically mark as phising / safe
            if int(response_data[0]["confidence"]) >= 90:
                # If the decision is phishing, then move the message
                if response_data[0]["decision"] == "Phishing":
                    mark_as_phishing(gmail_data[0], msg["id"], gmail_data[2])
                    mark_as_read(gmail_data[0], msg["id"])

            # if the confidence is below 90, send a telegram message to the user
            else:
                # Add it to the pending list of emails to be checked
                add_pending(msg["id"], email["Subject"], email["From"])
                # Send the message to telegram
                asyncio.run(send_telegram_message(response_data[1], msg["id"]))