from config.gmail.get_gmail import (
    get_gmail_service, get_message_text, get_unread_messages,
    get_or_create_label)
from config.telegram_ollama_bot.ollama import (
    get_user_prompt, get_bot_prompt, get_bot_response)
from config.telegram_ollama_bot.telegram_notifications import send_telegram_message
from config.telegram_ollama_bot.pending_approvals import add_pending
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
        # Gather data and send to LLM
        email = get_message_text(gmail_data[0], msg["id"])
        userPrompt = get_user_prompt(email)
        botPrompt = get_bot_prompt(userPrompt)
        response_data = get_bot_response(botPrompt)
        print(response_data)
        # if the decision is Phishing, then it will send a telegram message etc.
        if response_data[0]["decision"] == "Phishing":
            # Add it to the pending list of emails to be checked
            add_pending(msg["id"], email["Subject"], email["From"])
            # Send the message to telegram
            asyncio.run(send_telegram_message(response_data[1], msg["id"]))