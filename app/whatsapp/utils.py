import re
from typing import List, Dict, Optional


# ------------------------------------------------------
# Text & Message Helpers
# ------------------------------------------------------

def normalize_text(text: str) -> str:
    """
    Normalize incoming WhatsApp message text.
    """
    if not text:
        return ""
    return text.lower().strip()


def is_numeric_choice(text: str) -> bool:
    """
    Check if user replied with a number like '1', '2', etc.
    """
    return bool(re.fullmatch(r"\d+", text.strip()))


def extract_choice_number(text: str) -> Optional[int]:
    """
    Extract numeric choice from message.
    Example: '2' -> 2
    """
    text = text.strip()
    if text.isdigit():
        return int(text)
    return None


# ------------------------------------------------------
# File Matching & Formatting
# ------------------------------------------------------

def filter_matching_files(
    query: str,
    files: List[Dict],
    limit: int = 5
) -> List[Dict]:
    """
    Filter Drive files whose names contain query keywords.
    """
    query = normalize_text(query)
    keywords = query.split()

    scored = []

    for f in files:
        name = normalize_text(f.get("name", ""))
        score = sum(1 for k in keywords if k in name)
        if score > 0:
            scored.append((score, f))

    scored.sort(key=lambda x: x[0], reverse=True)
    return [f for _, f in scored[:limit]]


def format_file_list(files: List[Dict]) -> str:
    """
    Format files as WhatsApp-friendly numbered list.
    """
    if not files:
        return "❌ No matching files found."

    lines = ["📂 *Matching files:*"]
    for i, f in enumerate(files, start=1):
        lines.append(f"{i}. {f.get('name')}")

    lines.append("\nReply with the *number* to receive the file.")
    return "\n".join(lines)


# ------------------------------------------------------
# Session / State Helpers
# ------------------------------------------------------

def build_session_key(phone_number: str) -> str:
    """
    Create a session key per WhatsApp user.
    """
    return phone_number.replace("whatsapp:", "")


def is_followup_message(text: str) -> bool:
    """
    Detect if message is likely a follow-up (number reply).
    """
    return is_numeric_choice(text)


# ------------------------------------------------------
# Validation
# ------------------------------------------------------

def safe_index_access(items: List, index: int):
    """
    Safely access list item using 1-based index.
    """
    if index < 1 or index > len(items):
        return None
    return items[index - 1]
