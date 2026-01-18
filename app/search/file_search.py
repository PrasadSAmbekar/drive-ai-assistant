import json
from datetime import datetime
import os

METADATA_FILE = "app/drive/metadata.json"


def load_metadata():
    if not os.path.exists(METADATA_FILE):
        raise FileNotFoundError("metadata.json not found")
    with open(METADATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def find_best_file(user_query: str):
    files = load_metadata()
    query = user_query.lower()

    # 1. Filter by intent
    if "resume" in query:
        candidates = [f for f in files if f.get("type") == "resume"]
    else:
        candidates = files

    if not candidates:
        return None

    # 2. If user wants latest
    if "latest" in query or "new" in query:
        candidates.sort(
            key=lambda x: datetime.fromisoformat(
                x["modifiedTime"].replace("Z", "")
            ),
            reverse=True,
        )

    return candidates[0]
