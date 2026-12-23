from datetime import datetime, timezone

def get_current_time():
    return datetime.now(timezone.utc).isoformat()

def clean_text(text):
    return " ".join(text.split())
