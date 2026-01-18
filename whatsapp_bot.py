from fastapi import FastAPI, Request, Form
from fastapi.responses import PlainTextResponse
from twilio.twiml.messaging_response import MessagingResponse
import json
import os

app = FastAPI()

# Load metadata.json
METADATA_FILE = "app/drive/metadata.json"

def load_metadata():
    if not os.path.exists(METADATA_FILE):
        return []
    with open(METADATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def search_file(query):
    files = load_metadata()
    query = query.lower()
    results = []

    for f in files:
        name = f["name"].lower()
        summary = f.get("summary", "").lower()

        if query in name or query in summary:
            results.append(f)

    return results[:3]  # top 3 results

# Twilio webhook
@app.post("/whatsapp")
async def whatsapp_webhook(request: Request):
    form = await request.form()
    incoming_msg = form.get("Body", "")
    resp = MessagingResponse()

    if not incoming_msg.strip():
        resp.message("Send a file name or keyword to search your Drive")
        return PlainTextResponse(str(resp), media_type="application/xml")

    results = search_file(incoming_msg)

    if not results:
        resp.message("No matching files found in your Drive 😞")
    else:
        msg = "Found files:\n"
        for f in results:
            msg += f"- {f['name']}\n"
        resp.message(msg)

    return PlainTextResponse(str(resp), media_type="application/xml")


@app.post("/whatsapp")
async def whatsapp_webhook(request: Request):
    form = await request.form()
    incoming_msg = form.get("Body", "").strip()
    resp = MessagingResponse()
    msg_lower = incoming_msg.lower()

    # Handle special commands first
    if msg_lower == "confirm":
        resp.message("✅ Your appointment is confirmed!")
        return PlainTextResponse(str(resp), media_type="application/xml")
    
    elif msg_lower == "join code":
        resp.message("Here is your join code: ABC123")
        return PlainTextResponse(str(resp), media_type="application/xml")
    
    # Default: search Google Drive metadata
    if not incoming_msg:
        resp.message("Send a file name or keyword to search your Drive")
        return PlainTextResponse(str(resp), media_type="application/xml")

    results = search_file(incoming_msg)

    if not results:
        resp.message("No matching files found in your Drive 😞")
    else:
        msg = "Found files:\n"
        for f in results:
            msg += f"- {f['name']}\n"
        resp.message(msg)

    return PlainTextResponse(str(resp), media_type="application/xml")
