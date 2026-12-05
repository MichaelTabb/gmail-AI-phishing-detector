import json

PENDING_FILE = "config/json/pending_approvals.json"

def load_pending():
    try:
        with open(PENDING_FILE, "r") as f:
            return json.load(f)

    except:
        return {}

def save_pending(data):
    with open(PENDING_FILE, "w") as f:
        json.dump(
            data,
            f,
            indent=4
        )

def add_pending(msg_id, subject, sender):
    pending = load_pending()

    pending[msg_id] = {
        "subject": subject,
        "sender": sender
    }

    save_pending(pending)

def remove_pending(msg_id):
    pending = load_pending()

    if msg_id in pending:
        del pending[msg_id]

    save_pending(pending)