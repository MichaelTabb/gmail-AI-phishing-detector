# Gmail Phishing Detector

An AI-powered phishing detection system that monitors unread Gmail messages, analyzes them using a local Large Language Model (LLM), and sends suspicious emails to Telegram for human review before taking action.

## **Important User Guides**
For user guides for files, they are located inside of the guides/ folder. These guides will help with setting up all of the APIs and the necessary software for this project to run. There is a lot of setup but is necessary.

**Important Guides:**

* gmail_API_setup.md
* Google_Safe_Browsing_setup.md
* Ollama_install.md
* Telegram_setup.md
* VirusTotal_setup.md

## Features

* Retrieves unread emails from Gmail
* Uses a local LLM (Ollama) to classify emails
* Uses Google Safe Browsing and VirusTotal URL scanning to improve results
* Stores process emails into JSON so they aren't processed again
* Sends analysis results to Telegram is classified as phishing
* Uses Human-in-the-Loop for users to review emails before taking action
* Runs locally for enhanced privacy
* Fully configurable through environment variables

## How It Works

1. Retrieve unread emails from Gmail.
2. Extract the email content.
3. Send the content to the LLM for analysis.
4. Receive:
   - Sender of the email
   - Subject of the email
   - Classification (Phishing / Legitimate)
   - Explanation
5. Send the result to Telegram when classified as phishing.
6. Email is moved to the appropriate folder based on the response.

## Architecture

```text
Gmail
  │
  ▼
Unread Emails
  │
  ▼
Phishing Detector
  │
  ▼
Ollama LLM
  │
  ▼
Classification Result
  │
  ▼
Telegram Notification
  │
  ▼
Move Email to Folder
```

## Tech Stack

- Python
- Gmail API
- Ollama
- Telegram Bot API
- JSON
- OAuth 2.0

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/MichaelTabb/gmail-AI-phishing-detector.git
cd gmail-AI-phishing-detector
```

### 2. Create a virtual environment

For the program to run correctly, you need to create a virtual environment and run the program through there.

Create the virtual environment:

```bash
python -m venv venv
```

Activate it:

Windows:

```bash
venv\Scripts\activate
```

Linux:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root:

```env
TELEGRAM_BOT_TOKEN = ""
TELEGRAM_CHAT_ID = ""
OLLAMA_URL = ""
VIRUSTOTAL_API_KEY = ""
GOOGLE_SAFE_BROWSING_API_KEY = ""
```

Never upload the `.env` file to GitHub.

## Running the Application

There will be 2 files that need to be ran. telegram_listener.py is designed to run 24/7 as the file listens for the user replies from telegram. main.py is designed to be ran every couple of minutes to start reading the unread emails.

telegram_listener.py:
```bash
python -m config.telegram_ollama_bot.telegram_listener
```

main.py:
```bash
python main.py
```

## Project Structure

```text
gmail-phishing-detector/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env
│
├── config/
├── guides/
```

## Example Output

```text
From: John Doe
Subject: Test Email
Classification: Phishing
Reason: The email contains urgency language, suspicious links,
and requests credential verification.
```

## Security

- API keys are stored in environment variables.
- Sensitive files are excluded using `.gitignore`.
- Gmail authentication uses OAuth 2.0.

## Future Improvements

* Attachment scanning
* Email sender reputation analysis
* Statistics and reporting

## License

This project is licensed under the MIT License. See the LICENSE file for details.

## Author

Michael Tabbinor

## Contributions

This project is maintained for personal use and learning purposes.

While users are welcome to fork and use the code for personal use, pull requests and code contributions are not currently being accepted. However, users can create issues for improvements to the code. Rules around contributions may change in the future.

