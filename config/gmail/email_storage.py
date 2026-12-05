import json

json_file = "config/json/email_storage.json"

# Load the JSON file
def load_pending():
    try:
        with open(json_file, "r") as f:
            return json.load(f)

    except:
        return {}

# Save an email to the JSON file
def save_pending(data):
    with open(json_file, "w") as f:
        json.dump(
            data,
            f,
            indent=4
        )

# Add the email contents to save to the JSON file
def add_pending(msg_id, sender, subject, confidence, decision):
    pending = load_pending()

    pending[msg_id] = {
        "msg_id": msg_id,
        "sender": sender,
        "subject": subject,
        "confidence": confidence,
        "decision": decision,
    }

    save_pending(pending)