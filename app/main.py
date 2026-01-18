from fastapi import FastAPI
from app.drive.scanner import list_files

app = FastAPI(title="Drive AI Assistant")

@app.get("/")
def health_check():
    return {"status": "running"}

@app.get("/drive/files")
def get_drive_files():
    return list_files()
