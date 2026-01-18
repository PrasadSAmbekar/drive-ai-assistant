# from app.drive.client import get_drive_service
# import io
# from googleapiclient.http import MediaIoBaseDownload

# def download_file(file_id, file_name):
#     service = get_drive_service()
#     request = service.files().get_media(fileId=file_id)
    
#     fh = io.FileIO(f"app/drive/temp/{file_name}", "wb")
#     downloader = MediaIoBaseDownload(fh, request)
    
#     done = False
#     while not done:
#         status, done = downloader.next_chunk()
#         print(f"Downloading {file_name}: {int(status.progress() * 100)}%")
    
#     fh.close()
#     return f"app/drive/temp/{file_name}"


# # import pdfplumber

# # def extract_text_from_pdf(file_path):
# #     text = ""
# #     with pdfplumber.open(file_path) as pdf:
# #         for page in pdf.pages:
# #             text += page.extract_text() + "\n"
# #     return text


# # def extract_text_from_google_doc(file_id, file_name):
# #     service = get_drive_service()
# #     request = service.files().export_media(fileId=file_id, mimeType='text/plain')
    
# #     fh = io.FileIO(f"app/drive/temp/{file_name}.txt", "wb")
# #     downloader = MediaIoBaseDownload(fh, request)
    
# #     done = False
# #     while not done:
# #         status, done = downloader.next_chunk()
# #     fh.close()
    
# #     with open(f"app/drive/temp/{file_name}.txt", "r", encoding="utf-8") as f:
# #         text = f.read()
#     return text

# app/drive/extractor.py
from app.drive.client import get_drive_service
import io
import pdfplumber
import os
from googleapiclient.http import MediaIoBaseDownload

TEMP_DIR = "app/drive/temp/"
os.makedirs(TEMP_DIR, exist_ok=True)

def download_file(file_id, file_name):
    service = get_drive_service()
    request = service.files().get_media(fileId=file_id)
    
    file_path = os.path.join(TEMP_DIR, file_name)
    fh = io.FileIO(file_path, "wb")
    downloader = MediaIoBaseDownload(fh, request)
    
    done = False
    while not done:
        status, done = downloader.next_chunk()
        print(f"Downloading {file_name}: {int(status.progress() * 100)}%")
    
    fh.close()
    return file_path

# PDF

def extract_text_from_pdf(file_path):
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text

# Google Docs
def extract_text_from_google_doc(file_id, file_name):
    service = get_drive_service()
    request = service.files().export_media(fileId=file_id, mimeType='text/plain')
    
    file_path = os.path.join(TEMP_DIR, f"{file_name}.txt")
    fh = io.FileIO(file_path, "wb")
    downloader = MediaIoBaseDownload(fh, request)
    
    done = False
    while not done:
        status, done = downloader.next_chunk()
    fh.close()
    
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()
    return text
