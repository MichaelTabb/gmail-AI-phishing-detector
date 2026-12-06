# Telegram Bot Setup

This guide explains how to configure Telegram for the Gmail AI Phishing Detector.

---

# Prerequisites

* Installation of project (found in the README.md)

---

# 1. Create a Telegram Bot

Open Telegram and search for:

```text
@BotFather
```

Select the verified BotFather account.

---

# 2. Create a New Bot

Send:

```text
/newbot
```

BotFather will ask for:

### Bot Name

Example:

```text
Gmail Phishing Detector
```

### Bot Username

Example:

```text
gmail_phishing_detector_bot
```

The username must end with:

```text
bot
```

or

```text
_bot
```

---

# 3. Save the Bot Token

Once the bot has been created, BotFather will provide a token. Save this token in the .env file you have created under:
```env
TELEGRAM_BOT_TOKEN = ""
```

---

# 4. Start the Bot

Open the link provided by BotFather or search for your bot.


# 5. Get Your Chat ID

On telegram, search for

```text
@idbot
```

and select the verified bot.

Next, type 

```text
/start
```

to get your chat information, including your chat ID. Add this ID to your .env file:

```env
TELEGRAM_CHAT_ID = ""
```
---

# 6. Telegram Commands

When the **telegram_listener.py** file is running, you are able to use commands to get extra information. To get a list of commands that you can use the command:

```text
/help
```

to get the list of usable commands. 

---

# 7. Human-in-the-Loop Approval

When a phishing email is detected the bot sends a Telegram notification containing approval buttons:

```text
Move To Phishing
Mark Safe
```

### Move To Phishing

Moves the Gmail message into the phishing label.

### Mark Safe

Leaves the Gmail message untouched and removes the approval request.