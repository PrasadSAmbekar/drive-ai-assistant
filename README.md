# 📂 Google Drive–Empowered WhatsApp AI Assistant

A WhatsApp-based assistant that allows users to search and retrieve content from their Google Drive using natural text queries.

This project integrates **Google Drive API**, **FastAPI**, **Twilio WhatsApp Sandbox**, and **ngrok** to create a document-aware assistant capable of retrieving relevant files based on user messages.

---

## 🚀 Features

- 🔐 Google Drive OAuth authentication  
- 📥 Drive file synchronization  
- 📄 Text extraction (PDF, DOCX, Google Docs)  
- 🧠 Metadata indexing  
- 💬 WhatsApp chatbot via Twilio  
- 🌐 ngrok-based webhook exposure  
- 🔎 Keyword-based document search  

---

## 🏗️ System Architecture

### High-Level Flow

User (WhatsApp)
│
▼
Twilio WhatsApp Sandbox
│ (Webhook)
▼
FastAPI Backend
│
▼
Metadata Search Engine
│
▼
Google Drive Files



### Architecture Explanation

- User sends a query via WhatsApp  
- Twilio forwards the message to a FastAPI webhook  
- Backend searches indexed Google Drive metadata  
- Matching file details are returned to the user  

---

## 🧩 Component Breakdown

### 1️⃣ Google Drive Integration
- OAuth 2.0 authentication  
- File listing and filtering  
- Binary file download  
- Google Docs text export  
- Read-only Drive access  

### 2️⃣ Document Processing
- PDF parsing using **PyPDF2**  
- DOCX parsing using **python-docx**  
- Google Docs → plain text conversion  
- Basic document classification  

### 3️⃣ Storage Layer
- JSON-based metadata storage  
- Temporary local caching  
- No database (prototype stage)  

### 4️⃣ WhatsApp API Layer
- FastAPI webhook endpoint  
- Twilio request parsing  
- WhatsApp-compatible response formatting  

---

## 🗂️ Project Structure

drive-ai-assistant/
│
├── app/
│ ├── drive/
│ │ ├── auth.py # Google OAuth logic
│ │ ├── reader.py # Download & text extraction
│ │ ├── metadata.json # Indexed Drive metadata
│ │ └── temp/ # Temporary downloads
│ │
│ └── whatsapp/
│ └── whatsapp_bot.py # Twilio webhook handler
│
├── scripts/
│ ├── initial_sync.py # Drive sync & indexing
│ └── test_search.py # Metadata search test
│
├── credentials.json
├── requirements.txt
└── README.md


---

## 🧰 Tech Stack

| Layer        | Technology |
|-------------|------------|
| Backend     | Python, FastAPI |
| APIs        | Google Drive API, Twilio API |
| Messaging   | WhatsApp Sandbox |
| Parsing     | PyPDF2, python-docx |
| Tunneling   | ngrok |

---

## 📦 Installation

### Install dependencies

```bash
pip install -r requirements.txt
```

## 🔐 Google Drive Setup

1. Create a **Google Cloud Project**
2. Enable **Google Drive API**
3. Create **OAuth 2.0 credentials** (Application type: Desktop App)
4. Download the generated `credentials.json`
5. Place `credentials.json` in the project root directory

---

### 🔄 Initial Drive Sync

Indexes Google Drive files and builds the metadata store.

```bash
python -m scripts.initial_sync
```
---

## 💬 WhatsApp Bot Setup
##### Start Backend Server

```bash
uvicorn app.whatsapp.whatsapp_bot:app --reload --port 8000
```

##### Expose Webhook Using ngrok
```bash
ngrok http 8000
```

##### Configure Twilio Webhook
Set the webhook URL in the Twilio WhatsApp Sandbox:
```bash
https://<ngrok-id>.ngrok.io/whatsapp
```

##### 🧪 Sample Queries
```bash
latest resume
cv pdf
software engineer resume
```
--- 

## ⚠️ Limitations

Keyword-based search only

Single-user Google Drive support

JSON-based metadata storage

WhatsApp Sandbox environment

---

## 🚀 Future Improvements

Semantic search using embeddings

AI-powered document Q&A

Database-backed metadata storage

Multi-user Google Drive support

Production WhatsApp API integration

---

## 👨‍💻 Author

Prasad Shivaji Ambekar
Computer Science Graduate (NSUT)
Software Development | Cloud APIs | AI Systems
