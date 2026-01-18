import io
import os
from googleapiclient.http import MediaIoBaseDownload
from app.drive.auth import get_drive_service

DOWNLOAD_DIR = "app/drive/downloads"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)


def download_file(file_id, filename):
    service = get_drive_service()

    request = service.files().get_media(fileId=file_id)
    file_path = os.path.join(DOWNLOAD_DIR, filename)

    fh = io.FileIO(file_path, "wb")
    downloader = MediaIoBaseDownload(fh, request)

    done = False
    while not done:
        _, done = downloader.next_chunk()

    return file_path
