from app.drive.client import get_drive_service

def list_files(page_size=20):
    service = get_drive_service()

    results = service.files().list(
        pageSize=page_size,
        fields="files(id, name, mimeType, modifiedTime, size)"
    ).execute()

    return results.get("files", [])
