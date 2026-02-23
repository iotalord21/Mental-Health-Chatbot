import json
import os
from datetime import datetime
import pandas as pd

DATA_FILE = "data/chat_logs.json"


def _ensure_data_file():
    os.makedirs("data", exist_ok=True)
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump([], f)


def _safe_load_json():
    _ensure_data_file()
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            content = f.read().strip()
            if not content:
                return []
            return json.loads(content)
    except json.JSONDecodeError:
        return []


def log_mood(user_text, emotion, confidence):
    data = _safe_load_json()

    entry = {
        "timestamp": datetime.now().isoformat(),
        "text": user_text,
        "emotion": emotion,
        "confidence": round(confidence, 3)
    }

    data.append(entry)

    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


def load_mood_history():
    return _safe_load_json()


def get_mood_dataframe():
    data = load_mood_history()
    if not data:
        return pd.DataFrame()

    df = pd.DataFrame(data)
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    return df
