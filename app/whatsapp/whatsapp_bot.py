# # # # # # # # # from fastapi import FastAPI, Request, Form
# # # # # # # # # from fastapi.responses import PlainTextResponse
# # # # # # # # # from twilio.twiml.messaging_response import MessagingResponse
# # # # # # # # # import json
# # # # # # # # # import os

# # # # # # # # # app = FastAPI()

# # # # # # # # # # Load metadata.json
# # # # # # # # # METADATA_FILE = "app/drive/metadata.json"

# # # # # # # # # def load_metadata():
# # # # # # # # #     if not os.path.exists(METADATA_FILE):
# # # # # # # # #         return []
# # # # # # # # #     with open(METADATA_FILE, "r", encoding="utf-8") as f:
# # # # # # # # #         return json.load(f)

# # # # # # # # # def search_file(query):
# # # # # # # # #     files = load_metadata()
# # # # # # # # #     query = query.lower()
# # # # # # # # #     results = []

# # # # # # # # #     for f in files:
# # # # # # # # #         name = f["name"].lower()
# # # # # # # # #         summary = f.get("summary", "").lower()

# # # # # # # # #         if query in name or query in summary:
# # # # # # # # #             results.append(f)

# # # # # # # # #     return results[:3]  # top 3 results

# # # # # # # # # # Twilio webhook
# # # # # # # # # @app.post("/whatsapp")
# # # # # # # # # async def whatsapp_webhook(request: Request):
# # # # # # # # #     form = await request.form()
# # # # # # # # #     incoming_msg = form.get("Body", "")
# # # # # # # # #     resp = MessagingResponse()

# # # # # # # # #     if not incoming_msg.strip():
# # # # # # # # #         resp.message("Send a file name or keyword to search your Drive")
# # # # # # # # #         return PlainTextResponse(str(resp), media_type="application/xml")

# # # # # # # # #     results = search_file(incoming_msg)

# # # # # # # # #     if not results:
# # # # # # # # #         resp.message("No matching files found in your Drive 😞")
# # # # # # # # #     else:
# # # # # # # # #         msg = "Found files:\n"
# # # # # # # # #         for f in results:
# # # # # # # # #             msg += f"- {f['name']}\n"
# # # # # # # # #         resp.message(msg)

# # # # # # # # #     return PlainTextResponse(str(resp), media_type="application/xml")


# # # # # # # # from fastapi import FastAPI, Request, Form
# # # # # # # # from fastapi.responses import PlainTextResponse
# # # # # # # # from twilio.twiml.messaging_response import MessagingResponse
# # # # # # # # import json
# # # # # # # # import os

# # # # # # # # app = FastAPI()

# # # # # # # # # Load metadata.json
# # # # # # # # METADATA_FILE = "app/drive/metadata.json"

# # # # # # # # def load_metadata():
# # # # # # # #     if not os.path.exists(METADATA_FILE):
# # # # # # # #         return []
# # # # # # # #     with open(METADATA_FILE, "r", encoding="utf-8") as f:
# # # # # # # #         return json.load(f)

# # # # # # # # def search_file(query):
# # # # # # # #     files = load_metadata()
# # # # # # # #     query = query.lower()
# # # # # # # #     results = []

# # # # # # # #     for f in files:
# # # # # # # #         name = f["name"].lower()
# # # # # # # #         summary = f.get("summary", "").lower()

# # # # # # # #         if query in name or query in summary:
# # # # # # # #             results.append(f)

# # # # # # # #     return results[:3]  # top 3 results

# # # # # # # # # Twilio webhook
# # # # # # # # @app.post("/whatsapp")
# # # # # # # # async def whatsapp_webhook(request: Request):
# # # # # # # #     form = await request.form()
# # # # # # # #     incoming_msg = form.get("Body", "")
# # # # # # # #     resp = MessagingResponse()

# # # # # # # #     if not incoming_msg.strip():
# # # # # # # #         resp.message("Send a file name or keyword to search your Drive")
# # # # # # # #         return PlainTextResponse(str(resp), media_type="application/xml")

# # # # # # # #     results = search_file(incoming_msg)

# # # # # # # #     if not results:
# # # # # # # #         resp.message("No matching files found in your Drive 😞")
# # # # # # # #     else:
# # # # # # # #         msg = "Found files:\n"
# # # # # # # #         for f in results:
# # # # # # # #             msg += f"- {f['name']}\n"
# # # # # # # #         resp.message(msg)

# # # # # # # #     return PlainTextResponse(str(resp), media_type="application/xml")


# # # # # # # # @app.post("/whatsapp")
# # # # # # # # async def whatsapp_webhook(request: Request):
# # # # # # # #     form = await request.form()
# # # # # # # #     incoming_msg = form.get("Body", "").strip()
# # # # # # # #     resp = MessagingResponse()
# # # # # # # #     msg_lower = incoming_msg.lower()

# # # # # # # #     # Handle special commands first
# # # # # # # #     if msg_lower == "confirm":
# # # # # # # #         resp.message("✅ Your appointment is confirmed!")
# # # # # # # #         return PlainTextResponse(str(resp), media_type="application/xml")
    
# # # # # # # #     elif msg_lower == "join code":
# # # # # # # #         resp.message("Here is your join code: ABC123")
# # # # # # # #         return PlainTextResponse(str(resp), media_type="application/xml")
    
# # # # # # # #     # Default: search Google Drive metadata
# # # # # # # #     if not incoming_msg:
# # # # # # # #         resp.message("Send a file name or keyword to search your Drive")
# # # # # # # #         return PlainTextResponse(str(resp), media_type="application/xml")

# # # # # # # #     results = search_file(incoming_msg)

# # # # # # # #     if not results:
# # # # # # # #         resp.message("No matching files found in your Drive 😞")
# # # # # # # #     else:
# # # # # # # #         msg = "Found files:\n"
# # # # # # # #         for f in results:
# # # # # # # #             msg += f"- {f['name']}\n"
# # # # # # # #         resp.message(msg)

# # # # # # # #     return PlainTextResponse(str(resp), media_type="application/xml")

# # # # # # # if incoming_msg.lower() == "confirm":
# # # # # # #     resp.message("✅ Your appointment is confirmed!")
# # # # # # # elif incoming_msg.lower() == "join code":
# # # # # # #     resp.message("Here is your join code: ABC123")
# # # # # # # elif incoming_msg.lower() in ["help", "/help"]:
# # # # # # #     resp.message("Send a file name to search your Drive. Commands: Confirm, Join Code")
# # # # # # # else:
# # # # # # #     results = search_file(incoming_msg)
# # # # # # #     if not results:
# # # # # # #         resp.message("No matching files found in your Drive 😞")
# # # # # # #     else:
# # # # # # #         msg = "Found files:\n"
# # # # # # #         for f in results:
# # # # # # #             link = f.get("link", "")
# # # # # # #             msg += f"- {f['name']} {link}\n"
# # # # # # #         resp.message(msg)


# # # # # # from fastapi import FastAPI, Request
# # # # # # from fastapi.responses import PlainTextResponse
# # # # # # from twilio.twiml.messaging_response import MessagingResponse
# # # # # # import json
# # # # # # import os
# # # # # # import datetime

# # # # # # app = FastAPI()

# # # # # # # =========================
# # # # # # # CONFIGURATION
# # # # # # # =========================
# # # # # # METADATA_FILE = "app/drive/metadata.json"  # Path to your metadata.json
# # # # # # LOG_DIR = "logs"
# # # # # # LOG_FILE = os.path.join(LOG_DIR, "queries.json")
# # # # # # os.makedirs(LOG_DIR, exist_ok=True)

# # # # # # # =========================
# # # # # # # UTILITY FUNCTIONS
# # # # # # # =========================
# # # # # # def load_metadata():
# # # # # #     """Load metadata from JSON file"""
# # # # # #     if not os.path.exists(METADATA_FILE):
# # # # # #         return []
# # # # # #     with open(METADATA_FILE, "r", encoding="utf-8") as f:
# # # # # #         return json.load(f)

# # # # # # def search_file(query):
# # # # # #     """Search for files in metadata matching the query"""
# # # # # #     files = load_metadata()
# # # # # #     query = query.lower()
# # # # # #     results = []

# # # # # #     for f in files:
# # # # # #         name = f.get("name", "").lower()
# # # # # #         summary = f.get("summary", "").lower()
# # # # # #         if query in name or query in summary:
# # # # # #             results.append(f)

# # # # # #     return results[:3]  # Return top 3 matches

# # # # # # def log_query(user_number, query):
# # # # # #     """Log user queries to a JSON file"""
# # # # # #     entry = {
# # # # # #         "time": str(datetime.datetime.now()),
# # # # # #         "user": user_number,
# # # # # #         "query": query
# # # # # #     }

# # # # # #     if os.path.exists(LOG_FILE):
# # # # # #         with open(LOG_FILE, "r", encoding="utf-8") as f:
# # # # # #             data = json.load(f)
# # # # # #     else:
# # # # # #         data = []

# # # # # #     data.append(entry)
# # # # # #     with open(LOG_FILE, "w", encoding="utf-8") as f:
# # # # # #         json.dump(data, f, indent=2)

# # # # # # # =========================
# # # # # # # FASTAPI ENDPOINT
# # # # # # # =========================
# # # # # # @app.post("/whatsapp")
# # # # # # async def whatsapp_webhook(request: Request):
# # # # # #     """Twilio WhatsApp webhook"""
# # # # # #     form = await request.form()
# # # # # #     incoming_msg = form.get("Body", "").strip()
# # # # # #     user_number = form.get("From", "")
# # # # # #     resp = MessagingResponse()

# # # # # #     # Log the user query
# # # # # #     log_query(user_number, incoming_msg)

# # # # # #     if not incoming_msg:
# # # # # #         resp.message("Send a file name or keyword to search your Drive, or type /help for commands.")
# # # # # #         return PlainTextResponse(str(resp), media_type="application/xml")

# # # # # #     # =========================
# # # # # #     # COMMANDS
# # # # # #     # =========================
# # # # # #     msg_lower = incoming_msg.lower()

# # # # # #     if msg_lower == "confirm":
# # # # # #         resp.message("✅ Your appointment is confirmed!")
# # # # # #     elif msg_lower == "join code":
# # # # # #         resp.message("Here is your join code: ABC123")  # Replace with actual code logic if needed
# # # # # #     elif msg_lower in ["/help", "help"]:
# # # # # #         resp.message(
# # # # # #             "📌 Drive AI Assistant Commands:\n"
# # # # # #             "- Send any file name or keyword to search your Drive\n"
# # # # # #             "- Confirm → Confirm your appointment\n"
# # # # # #             "- Join code → Get your join code\n"
# # # # # #             "- /help → Show this message"
# # # # # #         )
# # # # # #     else:
# # # # # #         # Treat as search query
# # # # # #         results = search_file(incoming_msg)
# # # # # #         if not results:
# # # # # #             resp.message("No matching files found in your Drive 😞")
# # # # # #         else:
# # # # # #             msg_text = "Found files:\n"
# # # # # #             for f in results:
# # # # # #                 name = f.get("name", "Unnamed file")
# # # # # #                 link = f.get("link", "")  # If your metadata has Google Drive links
# # # # # #                 msg_text += f"- {name}"
# # # # # #                 if link:
# # # # # #                     msg_text += f" ({link})"
# # # # # #                 msg_text += "\n"
# # # # # #             resp.message(msg_text)

# # # # # #     return PlainTextResponse(str(resp), media_type="application/xml")


# # # # # # # =========================
# # # # # # # OPTIONAL: ROOT ENDPOINT
# # # # # # # =========================
# # # # # # @app.get("/")
# # # # # # async def root():
# # # # # #     return {"message": "Drive AI Assistant WhatsApp bot is running."}

# # # # # from fastapi import FastAPI, Request
# # # # # from fastapi.responses import PlainTextResponse
# # # # # from twilio.twiml.messaging_response import MessagingResponse

# # # # # from .utils import (
# # # # #     load_metadata,
# # # # #     ai_rank_files,
# # # # #     summarize_file,
# # # # #     save_session,
# # # # #     get_session
# # # # # )

# # # # # app = FastAPI()

# # # # # @app.post("/whatsapp")
# # # # # async def whatsapp_webhook(request: Request):
# # # # #     form = await request.form()
# # # # #     incoming_msg = form.get("Body", "").strip()
# # # # #     from_number = form.get("From")

# # # # #     resp = MessagingResponse()

# # # # #     if not incoming_msg:
# # # # #         resp.message("Send a file name or keyword 🔍")
# # # # #         return PlainTextResponse(str(resp), media_type="application/xml")

# # # # #     # ---------------- STEP 1: NUMBER SELECTION ----------------
# # # # #     if incoming_msg.isdigit():
# # # # #         results = get_session(from_number)
# # # # #         idx = int(incoming_msg) - 1

# # # # #         if not results or idx < 0 or idx >= len(results):
# # # # #             resp.message("❌ Invalid selection. Please search again.")
# # # # #             return PlainTextResponse(str(resp), media_type="application/xml")

# # # # #         file = results[idx]
# # # # #         summary = summarize_file(file)

# # # # #         msg = (
# # # # #             f"📄 *{file['name']}*\n\n"
# # # # #             f"🧠 {summary}\n\n"
# # # # #             f"🔗 {file.get('link','No link available')}"
# # # # #         )
# # # # #         resp.message(msg)
# # # # #         return PlainTextResponse(str(resp), media_type="application/xml")

# # # # #     # ---------------- STEP 2: SEARCH ----------------
# # # # #     files = load_metadata()
# # # # #     ranked = ai_rank_files(incoming_msg, files)

# # # # #     if not ranked:
# # # # #         resp.message("😞 No matching files found.")
# # # # #         return PlainTextResponse(str(resp), media_type="application/xml")

# # # # #     save_session(from_number, ranked)

# # # # #     reply = "📂 *Top matching files:*\n\n"
# # # # #     for i, f in enumerate(ranked, start=1):
# # # # #         reply += f"{i}️⃣ {f['name']}\n"

# # # # #     reply += "\nReply with file number (1/2/3) or file name."

# # # # #     resp.message(reply)
# # # # #     return PlainTextResponse(str(resp), media_type="application/xml")

# # # # # from fastapi import FastAPI, Request
# # # # # from fastapi.responses import PlainTextResponse
# # # # # from twilio.twiml.messaging_response import MessagingResponse

# # # # # import json
# # # # # import os
# # # # # import re

# # # # # app = FastAPI()

# # # # # # --------------------------------------------------
# # # # # # CONFIG
# # # # # # --------------------------------------------------

# # # # # METADATA_FILE = "app/drive/metadata.json"

# # # # # # In-memory session store (per WhatsApp number)
# # # # # USER_SESSIONS = {}

# # # # # # --------------------------------------------------
# # # # # # HELPERS
# # # # # # --------------------------------------------------

# # # # # def normalize_text(text: str) -> str:
# # # # #     return text.strip().lower()


# # # # # def load_metadata():
# # # # #     if not os.path.exists(METADATA_FILE):
# # # # #         return []
# # # # #     with open(METADATA_FILE, "r", encoding="utf-8") as f:
# # # # #         return json.load(f)


# # # # # def search_files(query: str, limit: int = 5):
# # # # #     files = load_metadata()
# # # # #     results = []

# # # # #     for f in files:
# # # # #         name = f.get("name", "").lower()
# # # # #         summary = f.get("summary", "").lower()

# # # # #         if query in name or query in summary:
# # # # #             results.append(f)

# # # # #     return results[:limit]


# # # # # def format_file_list(files):
# # # # #     msg = "📂 Matching files:\n\n"
# # # # #     for idx, f in enumerate(files, start=1):
# # # # #         msg += f"{idx}. {f['name']}\n"
# # # # #     msg += "\nReply with the file number (1, 2, 3...)"
# # # # #     return msg


# # # # # def extract_number(text: str):
# # # # #     match = re.search(r"\d+", text)
# # # # #     print("Extracted number match:", match, ' sos ', text)
# # # # #     if not match:
# # # # #         return None
# # # # #     return int(match.group()) - 1


# # # # # def is_number_message(text: str):
# # # # #     print("Checking if message is a number:", text)
# # # # #     return bool(re.search(r"\d+", text))


# # # # # def session_key(from_number: str):
# # # # #     return from_number


# # # # # # --------------------------------------------------
# # # # # # DRIVE PLACEHOLDERS (CONNECT YOUR LOGIC HERE)
# # # # # # --------------------------------------------------

# # # # # def get_file_download_link(file):
# # # # #     """
# # # # #     IMPORTANT:
# # # # #     WhatsApp (Twilio) requires PUBLIC URL for media.
# # # # #     You MUST generate a public Drive link or hosted URL.
# # # # #     """
# # # # #     return file.get("webViewLink") or file.get("downloadUrl")


# # # # # # --------------------------------------------------
# # # # # # WHATSAPP WEBHOOK
# # # # # # --------------------------------------------------

# # # # # @app.post("/whatsapp", response_class=PlainTextResponse)
# # # # # async def whatsapp_webhook(request: Request):
# # # # #     form = await request.form()

# # # # #     incoming_msg = form.get("Body", "")
# # # # #     from_number = form.get("From", "")

# # # # #     resp = MessagingResponse()
# # # # #     msg = resp.message()

# # # # #     if not incoming_msg:
# # # # #         msg.body("❗ Send a keyword to search your Drive files.")
# # # # #         return str(resp)

# # # # #     text = normalize_text(incoming_msg)
# # # # #     key = session_key(from_number)

# # # # #     # ----------------------------------------------
# # # # #     # STEP 2: USER SELECTS FILE NUMBER
# # # # #     # ----------------------------------------------
# # # # #     if is_number_message(text) and key in USER_SESSIONS:
# # # # #         idx = extract_number(text)
# # # # #         files = USER_SESSIONS[key]["files"]
# # # # #         print("User selected index:", idx)

# # # # #         if idx is None or idx < 0 or idx >= len(files):
# # # # #             msg.body("❌ Invalid number. Please reply with a valid file number.")
# # # # #             return str(resp)

# # # # #         selected = files[idx]
# # # # #         file_url = get_file_download_link(selected)
# # # # #         print(file_url)

# # # # #         if not file_url:
# # # # #             msg.body("⚠️ File found but cannot be shared publicly.")
# # # # #             return str(resp)

# # # # #         msg.body(f"📎 Sending file: *{selected['name']}*")
# # # # #         msg.media(file_url)

# # # # #         # Clear session
# # # # #         USER_SESSIONS.pop(key, None)
# # # # #         return str(resp)

# # # # #     # ----------------------------------------------
# # # # #     # STEP 1: NEW SEARCH
# # # # #     # ----------------------------------------------
# # # # #     results = search_files(text)

# # # # #     if not results:
# # # # #         msg.body("❌ No matching files found. Try another keyword.")
# # # # #         return str(resp)

# # # # #     USER_SESSIONS[key] = {
# # # # #         "query": text,
# # # # #         "files": results,
# # # # #     }

# # # # #     msg.body(format_file_list(results))
# # # # #     return str(resp)

# # # # # @app.post("/whatsapp")
# # # # # async def whatsapp_webhook(request: Request):
# # # # #     try:
# # # # #         form = await request.form()
# # # # #         incoming_msg = form.get("Body", "")
# # # # #         from_number = form.get("From", "")

# # # # #         resp = MessagingResponse()
# # # # #         msg = resp.message()

# # # # #         if not incoming_msg:
# # # # #             msg.body("❗ Send a keyword to search your Drive files.")
# # # # #             return PlainTextResponse(str(resp), media_type="application/xml")

# # # # #         text = incoming_msg.strip().lower()
# # # # #         key = from_number

# # # # #         # STEP 2: User selects file number
# # # # #         if text.isdigit() and key in USER_SESSIONS:
# # # # #             idx = int(text) - 1
# # # # #             files = USER_SESSIONS[key]["files"]

# # # # #             if idx < 0 or idx >= len(files):
# # # # #                 msg.body("❌ Invalid number. Try again.")
# # # # #                 return PlainTextResponse(str(resp), media_type="application/xml")

# # # # #             file = files[idx]
# # # # #             url = file.get("webViewLink") or file.get("downloadUrl")

# # # # #             if not url:
# # # # #                 msg.body("⚠️ File exists but has no public link.")
# # # # #                 return PlainTextResponse(str(resp), media_type="application/xml")

# # # # #             msg.body(f"📎 Sending: {file['name']}")
# # # # #             msg.media(url)
# # # # #             USER_SESSIONS.pop(key, None)

# # # # #             return PlainTextResponse(str(resp), media_type="application/xml")

# # # # #         # STEP 1: New search
# # # # #         results = search_files(text)

# # # # #         if not results:
# # # # #             msg.body("❌ No matching files found.")
# # # # #             return PlainTextResponse(str(resp), media_type="application/xml")

# # # # #         USER_SESSIONS[key] = {"files": results}
# # # # #         msg.body(format_file_list(results))

# # # # #         return PlainTextResponse(str(resp), media_type="application/xml")

# # # # #     except Exception as e:
# # # # #         # CRITICAL: never let webhook crash
# # # # #         resp = MessagingResponse()
# # # # #         resp.message("⚠️ Server error. Try again.")
# # # # #         print("ERROR:", e)

# # # # #         return PlainTextResponse(str(resp), media_type="application/xml")


# # # # from fastapi import FastAPI, Request, Response
# # # # from fastapi.responses import PlainTextResponse
# # # # from twilio.twiml.messaging_response import MessagingResponse

# # # # import json
# # # # import os
# # # # import re
# # # # import io

# # # # # 👉 import your Google Drive service
# # # # from app.drive.client import drive_service
# # # # from googleapiclient.http import MediaIoBaseDownload

# # # # app = FastAPI()

# # # # # --------------------------------------------------
# # # # # CONFIG
# # # # # --------------------------------------------------

# # # # METADATA_FILE = "app/drive/metadata.json"
# # # # USER_SESSIONS = {}  # per WhatsApp number

# # # # NGROK_BASE_URL = os.getenv("https://dirtily-nonextractable-jenice.ngrok-free.dev/whatsapp")  # e.g. https://abc123.ngrok-free.app

# # # # # --------------------------------------------------
# # # # # HELPERS
# # # # # --------------------------------------------------

# # # # def normalize_text(text: str) -> str:
# # # #     return text.strip().lower()


# # # # def load_metadata():
# # # #     if not os.path.exists(METADATA_FILE):
# # # #         return []
# # # #     with open(METADATA_FILE, "r", encoding="utf-8") as f:
# # # #         return json.load(f)


# # # # def search_files(query: str, limit: int = 5):
# # # #     results = []
# # # #     for f in load_metadata():
# # # #         name = f.get("name", "").lower()
# # # #         summary = f.get("summary", "").lower()
# # # #         if query in name or query in summary:
# # # #             results.append(f)
# # # #     return results[:limit]


# # # # def format_file_list(files):
# # # #     msg = "📂 *Matching files:*\n\n"
# # # #     for i, f in enumerate(files, start=1):
# # # #         msg += f"{i}. {f['name']}\n"
# # # #     msg += "\nReply with the *file number* (1, 2, 3...)"
# # # #     return msg


# # # # def extract_index(text: str):
# # # #     match = re.search(r"\d+", text)
# # # #     return int(match.group()) - 1 if match else None


# # # # # --------------------------------------------------
# # # # # FILE PROXY (CRITICAL FIX)
# # # # # --------------------------------------------------

# # # # @app.get("/files/{file_id}")
# # # # def serve_drive_file(file_id: str):
# # # #     """
# # # #     Twilio downloads from HERE.
# # # #     We download from Drive using OAuth and stream it.
# # # #     """
# # # #     request = drive_service.files().get_media(fileId=file_id)
# # # #     fh = io.BytesIO()
# # # #     downloader = MediaIoBaseDownload(fh, request)

# # # #     done = False
# # # #     while not done:
# # # #         _, done = downloader.next_chunk()

# # # #     return Response(
# # # #         content=fh.getvalue(),
# # # #         media_type="application/octet-stream",
# # # #         headers={"Content-Disposition": "inline"}
# # # #     )

# # # # # --------------------------------------------------
# # # # # WHATSAPP WEBHOOK (SINGLE ENDPOINT)
# # # # # --------------------------------------------------

# # # # @app.post("/whatsapp", response_class=PlainTextResponse)
# # # # async def whatsapp_webhook(request: Request):
# # # #     form = await request.form()
# # # #     incoming_msg = form.get("Body", "")
# # # #     from_number = form.get("From", "")

# # # #     resp = MessagingResponse()
# # # #     msg = resp.message()

# # # #     if not incoming_msg:
# # # #         msg.body("❗ Send a keyword to search your Drive.")
# # # #         return str(resp)

# # # #     text = normalize_text(incoming_msg)

# # # #     # --------------------------------------------------
# # # #     # STEP 2: FILE SELECTION
# # # #     # --------------------------------------------------
# # # #     if text.isdigit() and from_number in USER_SESSIONS:
# # # #         idx = extract_index(text)
# # # #         files = USER_SESSIONS[from_number]["files"]

# # # #         if idx is None or idx < 0 or idx >= len(files):
# # # #             msg.body("❌ Invalid number. Try again.")
# # # #             return str(resp)

# # # #         selected = files[idx]
# # # #         file_id = selected["file_id"]

# # # #         file_url = f"{NGROK_BASE_URL}/files/{file_id}"

# # # #         msg.body(f"📎 Sending: *{selected['name']}*")
# # # #         msg.media(file_url)

# # # #         USER_SESSIONS.pop(from_number, None)
# # # #         return str(resp)

# # # #     # --------------------------------------------------
# # # #     # STEP 1: SEARCH
# # # #     # --------------------------------------------------
# # # #     results = search_files(text)

# # # #     if not results:
# # # #         msg.body("❌ No matching files found.")
# # # #         return str(resp)

# # # #     USER_SESSIONS[from_number] = {
# # # #         "query": text,
# # # #         "files": results
# # # #     }

# # # #     msg.body(format_file_list(results))
# # # #     return str(resp)

# # # # app/whatsapp/whatsapp_bot.py

# # # from fastapi import FastAPI, Request
# # # from fastapi.responses import PlainTextResponse
# # # from fastapi.staticfiles import StaticFiles
# # # from twilio.twiml.messaging_response import MessagingResponse

# # # import os
# # # import json
# # # import re
# # # import io
# # # from google.oauth2 import service_account
# # # from googleapiclient.discovery import build
# # # from googleapiclient.http import MediaIoBaseDownload

# # # # ----------------------------
# # # # CONFIG
# # # # ----------------------------

# # # METADATA_FILE = "app/drive/metadata.json"
# # # TEMP_DIR = "temp"

# # # os.makedirs(TEMP_DIR, exist_ok=True)

# # # # ----------------------------
# # # # FastAPI App
# # # # ----------------------------

# # # app = FastAPI()
# # # app.mount("/files", StaticFiles(directory=TEMP_DIR), name="files")

# # # # In-memory session store (per WhatsApp number)
# # # USER_SESSIONS = {}

# # # # ----------------------------
# # # # GOOGLE DRIVE CLIENT
# # # # ----------------------------

# # # SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]
# # # SERVICE_ACCOUNT_FILE = "app/drive/credentials.json"

# # # credentials = service_account.Credentials.from_service_account_file(
# # #     SERVICE_ACCOUNT_FILE, scopes=SCOPES
# # # )
# # # drive_service = build("drive", "v3", credentials=credentials)

# # # # ----------------------------
# # # # HELPERS
# # # # ----------------------------

# # # def normalize_text(text: str) -> str:
# # #     return text.strip().lower()


# # # def load_metadata():
# # #     if not os.path.exists(METADATA_FILE):
# # #         return []
# # #     with open(METADATA_FILE, "r", encoding="utf-8") as f:
# # #         return json.load(f)


# # # def search_files(query: str, limit: int = 5):
# # #     files = load_metadata()
# # #     results = []

# # #     for f in files:
# # #         name = f.get("name", "").lower()
# # #         summary = f.get("summary", "").lower()
# # #         if query in name or query in summary:
# # #             results.append(f)

# # #     return results[:limit]


# # # def format_file_list(files):
# # #     msg = "📂 Matching files:\n\n"
# # #     for idx, f in enumerate(files, start=1):
# # #         msg += f"{idx}. {f['name']}\n"
# # #     msg += "\nReply with the file number (1, 2, 3...)"
# # #     return msg


# # # def extract_number(text: str):
# # #     match = re.search(r"\d+", text)
# # #     if not match:
# # #         return None
# # #     return int(match.group()) - 1


# # # def is_number_message(text: str):
# # #     return bool(re.search(r"\d+", text))


# # # def session_key(from_number: str):
# # #     return from_number

# # # # ----------------------------
# # # # FILE DOWNLOAD LINK (PUBLIC)
# # # # ----------------------------

# # # def get_file_download_link(file):
# # #     """
# # #     Fetches the file from Drive via service account, saves locally,
# # #     and returns a local URL that Twilio WhatsApp can access.
# # #     """

# # #     file_id = file.get("file_id")
# # #     mime_type = file.get("mimeType", "")

# # #     if not file_id:
# # #         return None

# # #     # Google Docs/Sheets/Slides → export as PDF
# # #     if mime_type.startswith("application/vnd.google-apps"):
# # #         export_mime = "application/pdf"
# # #         request = drive_service.files().export_media(fileId=file_id, mimeType=export_mime)
# # #         extension = ".pdf"
# # #     else:
# # #         request = drive_service.files().get_media(fileId=file_id)
# # #         extension = os.path.splitext(file.get("name"))[1] or ".pdf"

# # #     # Save locally in temp folder
# # #     local_path = os.path.join(TEMP_DIR, f"{file['name']}{extension}")

# # #     # Download file
# # #     fh = io.FileIO(local_path, mode="wb")
# # #     downloader = MediaIoBaseDownload(fh, request)
# # #     done = False
# # #     while not done:
# # #         status, done = downloader.next_chunk()

# # #     # Return the URL for WhatsApp
# # #     return f"http://127.0.0.1:8000/files/{os.path.basename(local_path)}"

# # # # ----------------------------
# # # # WHATSAPP WEBHOOK
# # # # ----------------------------

# # # @app.post("/whatsapp", response_class=PlainTextResponse)
# # # async def whatsapp_webhook(request: Request):
# # #     try:
# # #         form = await request.form()
# # #         incoming_msg = form.get("Body", "")
# # #         from_number = form.get("From", "")

# # #         resp = MessagingResponse()
# # #         msg = resp.message()

# # #         if not incoming_msg:
# # #             msg.body("❗ Send a keyword to search your Drive files.")
# # #             return PlainTextResponse(str(resp), media_type="application/xml")

# # #         text = normalize_text(incoming_msg)
# # #         key = session_key(from_number)

# # #         # ------------------------
# # #         # STEP 2: User selects file
# # #         # ------------------------
# # #         if is_number_message(text) and key in USER_SESSIONS:
# # #             idx = extract_number(text)
# # #             files = USER_SESSIONS[key]["files"]

# # #             if idx is None or idx < 0 or idx >= len(files):
# # #                 msg.body("❌ Invalid number. Please reply with a valid file number.")
# # #                 return PlainTextResponse(str(resp), media_type="application/xml")

# # #             selected = files[idx]
# # #             file_url = get_file_download_link(selected)

# # #             if not file_url:
# # #                 msg.body("⚠️ File found but cannot be shared publicly.")
# # #                 return PlainTextResponse(str(resp), media_type="application/xml")

# # #             msg.body(f"📎 Sending: *{selected['name']}*")
# # #             msg.media(file_url)

# # #             # Clear session
# # #             USER_SESSIONS.pop(key, None)
# # #             return PlainTextResponse(str(resp), media_type="application/xml")

# # #         # ------------------------
# # #         # STEP 1: New search
# # #         # ------------------------
# # #         results = search_files(text)

# # #         if not results:
# # #             msg.body("❌ No matching files found. Try another keyword.")
# # #             return PlainTextResponse(str(resp), media_type="application/xml")

# # #         USER_SESSIONS[key] = {"files": results}
# # #         msg.body(format_file_list(results))

# # #         return PlainTextResponse(str(resp), media_type="application/xml")

# # #     except Exception as e:
# # #         print("ERROR:", e)
# # #         resp = MessagingResponse()
# # #         resp.message("⚠️ Server error. Try again.")
# # #         return PlainTextResponse(str(resp), media_type="application/xml")


# # # app/whatsapp/whatsapp_bot.py
# # from fastapi import FastAPI, Request
# # from fastapi.responses import PlainTextResponse
# # from twilio.twiml.messaging_response import MessagingResponse

# # import os
# # import json
# # import re
# # from google.oauth2 import service_account
# # from googleapiclient.discovery import build

# # # --------------------------------------------------
# # # CONFIG
# # # --------------------------------------------------

# # SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]
# # SERVICE_ACCOUNT_FILE = {
# #   "type": "service_account",
# #   "project_id": "my-project",
# #   "private_key_id": "xxxx",
# #   "private_key": "-----BEGIN PRIVATE KEY-----\n...\n-----END PRIVATE KEY-----\n",
# #   "client_email": "my-service-account@my-project.iam.gserviceaccount.com",
# #   "client_id": "xxxx",
# #   "auth_uri": "https://accounts.google.com/o/oauth2/auth",
# #   "token_uri": "https://oauth2.googleapis.com/token",
# #   "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
# #   "client_x509_cert_url": "https://www.googleapis.com/robot/v1/metadata/x509/my-service-account@my-project.iam.gserviceaccount.com"
# # }

# # METADATA_FILE = "drive-ai-assistant/app/drive/metadata.json"

# # # In-memory session store (per WhatsApp number)
# # USER_SESSIONS = {}

# # # --------------------------------------------------
# # # GOOGLE DRIVE CLIENT
# # # --------------------------------------------------

# # credentials = service_account.Credentials.from_service_account_file(
# #     SERVICE_ACCOUNT_FILE, scopes=SCOPES
# # )
# # drive_service = build("drive", "v3", credentials=credentials)

# # # --------------------------------------------------
# # # HELPERS
# # # --------------------------------------------------

# # def normalize_text(text: str) -> str:
# #     return text.strip().lower()

# # def load_metadata():
# #     if not os.path.exists(METADATA_FILE):
# #         return []
# #     with open(METADATA_FILE, "r", encoding="utf-8") as f:
# #         return json.load(f)

# # def search_files(query: str, limit: int = 5):
# #     files = load_metadata()
# #     results = []

# #     for f in files:
# #         name = f.get("name", "").lower()
# #         summary = f.get("summary", "").lower()
# #         if query in name or query in summary:
# #             results.append(f)

# #     return results[:limit]

# # def format_file_list(files):
# #     msg = "📂 Matching files:\n\n"
# #     for idx, f in enumerate(files, start=1):
# #         msg += f"{idx}. {f['name']}\n"
# #     msg += "\nReply with the file number (1, 2, 3...) to get the file."
# #     return msg

# # def extract_number(text: str):
# #     match = re.search(r"\d+", text)
# #     if not match:
# #         return None
# #     return int(match.group()) - 1

# # def is_number_message(text: str):
# #     return bool(re.search(r"^\d+$", text.strip()))

# # def session_key(from_number: str):
# #     return from_number

# # def get_file_download_link(file):
# #     """
# #     Returns a publicly accessible link for WhatsApp.
# #     Must be a public Drive link shared with the service account or world-readable.
# #     """
# #     return file.get("webViewLink") or file.get("downloadUrl")

# # # --------------------------------------------------
# # # FASTAPI WHATSAPP WEBHOOK
# # # --------------------------------------------------

# # app = FastAPI()

# # @app.post("/whatsapp", response_class=PlainTextResponse)
# # async def whatsapp_webhook(request: Request):
# #     try:
# #         form = await request.form()
# #         incoming_msg = form.get("Body", "")
# #         from_number = form.get("From", "")

# #         resp = MessagingResponse()
# #         msg = resp.message()

# #         if not incoming_msg:
# #             msg.body("❗ Send a keyword to search your Drive files.")
# #             return PlainTextResponse(str(resp), media_type="application/xml")

# #         text = normalize_text(incoming_msg)
# #         key = session_key(from_number)

# #         # ----------------------------------------------
# #         # STEP 2: User selects file number
# #         # ----------------------------------------------
# #         if is_number_message(text) and key in USER_SESSIONS:
# #             idx = extract_number(text)
# #             files = USER_SESSIONS[key]["files"]

# #             if idx is None or idx < 0 or idx >= len(files):
# #                 msg.body("❌ Invalid number. Please reply with a valid file number.")
# #                 return PlainTextResponse(str(resp), media_type="application/xml")

# #             selected = files[idx]
# #             file_url = get_file_download_link(selected)

# #             if not file_url:
# #                 msg.body("⚠️ File found but cannot be shared publicly. Make sure it is shared in Drive.")
# #                 return PlainTextResponse(str(resp), media_type="application/xml")

# #             msg.body(f"📎 Sending file: *{selected['name']}*")
# #             msg.media(file_url)

# #             # Clear session
# #             USER_SESSIONS.pop(key, None)
# #             return PlainTextResponse(str(resp), media_type="application/xml")

# #         # ----------------------------------------------
# #         # STEP 1: New search
# #         # ----------------------------------------------
# #         results = search_files(text)
# #         if not results:
# #             msg.body("❌ No matching files found. Try another keyword.")
# #             return PlainTextResponse(str(resp), media_type="application/xml")

# #         # Store session for user
# #         USER_SESSIONS[key] = {"files": results}
# #         msg.body(format_file_list(results))
# #         return PlainTextResponse(str(resp), media_type="application/xml")

# #     except Exception as e:
# #         print("ERROR in webhook:", e)
# #         resp = MessagingResponse()
# #         resp.message("⚠️ Server error. Try again.")
# #         return PlainTextResponse(str(resp), media_type="application/xml")


# from fastapi import FastAPI, Request
# from fastapi.responses import PlainTextResponse
# from twilio.twiml.messaging_response import MessagingResponse

# import os
# import json
# import re
# from google.oauth2 import service_account
# from googleapiclient.discovery import build

# # --------------------------------------------------
# # CONFIG
# # --------------------------------------------------

# # Path to your service account JSON file
# SERVICE_ACCOUNT_FILE = "C:/Users/PrasadShivajiAmbekar/Desktop/Reail-world-porject/python-project/google-drive-empowered-whatsapp-bot/start/drive-ai-assistant/credentials.json"

# # SERVICE_ACCOUNT_FILE = "C:\Users\PrasadShivajiAmbekar\Desktop\Reail-world-porject\python-project\google-drive-empowered-whatsapp-bot\start\drive-ai-assistant\credentials.json"
# SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]

# METADATA_FILE = "app/drive/metadata.json"

# # In-memory session store (per WhatsApp number)
# USER_SESSIONS = {}

# # --------------------------------------------------
# # GOOGLE DRIVE CLIENT
# # --------------------------------------------------

# credentials = service_account.Credentials.from_service_account_file(
#     SERVICE_ACCOUNT_FILE,
#     scopes=SCOPES
# )

# # List files shared with service account
# drive_service = build("drive", "v3", credentials=credentials)
# results = drive_service.files().list(
#     pageSize=10,
#     fields="files(id, name, webViewLink)"
# ).execute()

# items = results.get('files', [])
# if not items:
#     print("No files found. Make sure your file is shared with the service account!")
# else:
#     for f in items:
#         print(f["name"], f["webViewLink"])
# print("Loaded service account credentials.", credentials)

# # --------------------------------------------------
# # HELPERS
# # --------------------------------------------------

# def normalize_text(text: str) -> str:
#     return text.strip().lower()

# def load_metadata():
#     if not os.path.exists(METADATA_FILE):
#         return []
#     with open(METADATA_FILE, "r", encoding="utf-8") as f:
#         return json.load(f)

# def search_files(query: str, limit: int = 5):
#     files = load_metadata()
#     results = []

#     for f in files:
#         name = f.get("name", "").lower()
#         summary = f.get("summary", "").lower()
#         if query in name or query in summary:
#             results.append(f)

#     return results[:limit]

# def format_file_list(files):
#     msg = "📂 Matching files:\n\n"
#     for idx, f in enumerate(files, start=1):
#         msg += f"{idx}. {f['name']}\n"
#     msg += "\nReply with the file number (1, 2, 3...) to get the file."
#     return msg

# def extract_number(text: str):
#     match = re.search(r"\d+", text)
#     if not match:
#         return None
#     return int(match.group()) - 1

# def is_number_message(text: str):
#     return bool(re.search(r"^\d+$", text.strip()))

# def session_key(from_number: str):
#     return from_number

# def get_file_download_link(file):
#     """
#     Returns a publicly accessible link for WhatsApp.
#     Must be a public Drive link shared with the service account or world-readable.
#     """
#     return file.get("webViewLink") or file.get("downloadUrl")

# # --------------------------------------------------
# # FASTAPI WHATSAPP WEBHOOK
# # --------------------------------------------------

# app = FastAPI()

# @app.post("/whatsapp", response_class=PlainTextResponse)
# async def whatsapp_webhook(request: Request):
#     try:
#         form = await request.form()
#         incoming_msg = form.get("Body", "")
#         from_number = form.get("From", "")

#         resp = MessagingResponse()
#         msg = resp.message()

#         if not incoming_msg:
#             msg.body("❗ Send a keyword to search your Drive files.")
#             return PlainTextResponse(str(resp), media_type="application/xml")

#         text = normalize_text(incoming_msg)
#         key = session_key(from_number)

#         # ----------------------------------------------
#         # STEP 2: User selects file number
#         # ----------------------------------------------
#         if is_number_message(text) and key in USER_SESSIONS:
#             idx = extract_number(text)
#             files = USER_SESSIONS[key]["files"]

#             if idx is None or idx < 0 or idx >= len(files):
#                 msg.body("❌ Invalid number. Please reply with a valid file number.")
#                 return PlainTextResponse(str(resp), media_type="application/xml")

#             selected = files[idx]
#             file_url = get_file_download_link(selected)

#             if not file_url:
#                 msg.body("⚠️ File found but cannot be shared publicly. Make sure it is shared in Drive.")
#                 return PlainTextResponse(str(resp), media_type="application/xml")

#             msg.body(f"📎 Sending file: *{selected['name']}*")
#             msg.media(file_url)

#             # Clear session
#             USER_SESSIONS.pop(key, None)
#             return PlainTextResponse(str(resp), media_type="application/xml")

#         # ----------------------------------------------
#         # STEP 1: New search
#         # ----------------------------------------------
#         results = search_files(text)
#         if not results:
#             msg.body("❌ No matching files found. Try another keyword.")
#             return PlainTextResponse(str(resp), media_type="application/xml")

#         # Store session for user
#         USER_SESSIONS[key] = {"files": results}
#         msg.body(format_file_list(results))
#         return PlainTextResponse(str(resp), media_type="application/xml")

#     except Exception as e:
#         print("ERROR in webhook:", e)
#         resp = MessagingResponse()
#         resp.message("⚠️ Server error. Try again.")
#         return PlainTextResponse(str(resp), media_type="application/xml")


from fastapi import FastAPI, Request
from fastapi.responses import PlainTextResponse
from twilio.twiml.messaging_response import MessagingResponse

import os
import json
import re
from google.oauth2 import service_account
from googleapiclient.discovery import build

# --------------------------------------------------
# CONFIG
# --------------------------------------------------

SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]
SERVICE_ACCOUNT_FILE = r"C:\Users\PrasadShivajiAmbekar\Desktop\Reail-world-porject\python-project\google-drive-empowered-whatsapp-bot\start\drive-ai-assistant\credentials.json"
METADATA_FILE = r"C:\Users\PrasadShivajiAmbekar\Desktop\Reail-world-porject\python-project\google-drive-empowered-whatsapp-bot\start\drive-ai-assistant\app\drive\metadata.json"

# In-memory session store (per WhatsApp number)
USER_SESSIONS = {}

# --------------------------------------------------
# GOOGLE DRIVE CLIENT
# --------------------------------------------------

credentials = service_account.Credentials.from_service_account_file(
    SERVICE_ACCOUNT_FILE, scopes=SCOPES
)
drive_service = build("drive", "v3", credentials=credentials)
print("Loaded service account credentials.", credentials)

# --------------------------------------------------
# HELPERS
# --------------------------------------------------

def normalize_text(text: str) -> str:
    return text.strip().lower()

def load_metadata():
    if not os.path.exists(METADATA_FILE):
        return []
    with open(METADATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def search_files(query: str, limit: int = 5):
    files = load_metadata()
    results = []

    for f in files:
        name = f.get("name", "").lower()
        summary = f.get("summary", "").lower()
        if query in name or query in summary:
            results.append(f)

    return results[:limit]

def format_file_list(files):
    msg = "📂 Matching files:\n\n"
    for idx, f in enumerate(files, start=1):
        msg += f"{idx}. {f['name']}\n"
    msg += "\nReply with the file number (1, 2, 3...) to get the file."
    return msg

def extract_number(text: str):
    match = re.search(r"\d+", text)
    if not match:
        return None
    return int(match.group()) - 1

def is_number_message(text: str):
    return bool(re.search(r"^\d+$", text.strip()))

def session_key(from_number: str):
    return from_number

def get_file_download_link(file):
    # Use the publicly shared webViewLink
    return file.get("webViewLink")

# --------------------------------------------------
# FASTAPI WHATSAPP WEBHOOK
# --------------------------------------------------

app = FastAPI()

@app.post("/whatsapp", response_class=PlainTextResponse)
async def whatsapp_webhook(request: Request):
    try:
        form = await request.form()
        incoming_msg = form.get("Body", "")
        from_number = form.get("From", "")

        resp = MessagingResponse()
        msg = resp.message()

        if not incoming_msg:
            msg.body("❗ Send a keyword to search your Drive files.")
            return PlainTextResponse(str(resp), media_type="application/xml")

        text = normalize_text(incoming_msg)
        key = session_key(from_number)

        # STEP 2: User selects file number
        if is_number_message(text) and key in USER_SESSIONS:
            idx = extract_number(text)
            files = USER_SESSIONS[key]["files"]

            if idx is None or idx < 0 or idx >= len(files):
                msg.body("❌ Invalid number. Please reply with a valid file number.")
                return PlainTextResponse(str(resp), media_type="application/xml")

            selected = files[idx]
            file_url = get_file_download_link(selected)

            if not file_url:
                msg.body("⚠️ File found but cannot be shared publicly. Make sure it is shared in Drive.")
                return PlainTextResponse(str(resp), media_type="application/xml")

            msg.body(f"📎 Sending file: *{selected['name']}*")
            msg.media(file_url)

            # Clear session
            USER_SESSIONS.pop(key, None)
            return PlainTextResponse(str(resp), media_type="application/xml")

        # STEP 1: New search
        results = search_files(text)
        if not results:
            msg.body("❌ No matching files found. Try another keyword.")
            return PlainTextResponse(str(resp), media_type="application/xml")

        # Store session for user
        USER_SESSIONS[key] = {"files": results}
        msg.body(format_file_list(results))
        return PlainTextResponse(str(resp), media_type="application/xml")

    except Exception as e:
        print("ERROR in webhook:", e)
        resp = MessagingResponse()
        resp.message("⚠️ Server error. Try again.")
        return PlainTextResponse(str(resp), media_type="application/xml")
