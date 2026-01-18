import io
from googleapiclient.http import MediaIoBaseDownload

EXPORT_MIME_MAP = {
    "application/vnd.google-apps.document": "text/plain",
    "application/vnd.google-apps.spreadsheet": "text/csv",
    "application/vnd.google-apps.presentation": "text/plain",
}

def download_file(service, file_id, mime_type):
    """
    Downloads or exports a Google Drive file and returns BytesIO
    """

    if mime_type.startswith("application/vnd.google-apps"):
        export_mime = EXPORT_MIME_MAP.get(mime_type)
        if not export_mime:
            return None

        request = service.files().export_media(
            fileId=file_id,
            mimeType=export_mime
        )
    else:
        request = service.files().get_media(fileId=file_id)

    fh = io.BytesIO()
    downloader = MediaIoBaseDownload(fh, request)
    done = False

    while not done:
        _, done = downloader.next_chunk()

    fh.seek(0)
    return fh


def extract_text_from_bytes(file_bytes, mime_type):
    """
    Extract text from downloaded content
    """

    if mime_type == "application/pdf":
        from PyPDF2 import PdfReader
        reader = PdfReader(file_bytes)
        return "\n".join(page.extract_text() or "" for page in reader.pages)

    if mime_type.startswith("application/vnd.google-apps"):
        return file_bytes.read().decode("utf-8", errors="ignore")

    if mime_type in [
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    ]:
        from docx import Document
        doc = Document(file_bytes)
        return "\n".join(p.text for p in doc.paragraphs)

    return ""
