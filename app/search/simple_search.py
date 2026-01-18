import json
import os

METADATA_FILE = "app/drive/metadata.json"

def search(query, limit=5):
    if not os.path.exists(METADATA_FILE):
        return []

    with open(METADATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    results = []
    query = query.lower()

    for item in data:
        text = (item.get("summary") or "").lower()
        if query in text:
            results.append(item)

    return results[:limit]
