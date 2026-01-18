# import os
# import json
# import shutil
# from app.drive.scanner import list_files
# from app.drive.extractor import download_file, extract_text_from_pdf, extract_text_from_google_doc
# from app.llm.metadata import generate_file_metadata

# # -----------------------------
# # Folders and files
# # -----------------------------
# TEMP_DIR = "app/drive/temp/"
# METADATA_DIR = "app/drive/"
# METADATA_FILE = os.path.join(METADATA_DIR, "metadata.json")

# # Ensure folders exist
# os.makedirs(TEMP_DIR, exist_ok=True)
# os.makedirs(METADATA_DIR, exist_ok=True)

# # Optional: clear temp folder at start
# if os.path.exists(TEMP_DIR):
#     shutil.rmtree(TEMP_DIR)
# os.makedirs(TEMP_DIR, exist_ok=True)

# # -----------------------------
# # Process a single file
# # -----------------------------
# def process_file(file):
#     file_id = file["id"]
#     file_name = file["name"]
#     mime_type = file.get("mimeType", "")

#     print(f"\nProcessing: {file_name} ({mime_type})")

#     try:
#         # Download file
#         local_path = download_file(file_id, file_name)

#         # Extract text based on file type
#         text = ""
#         if mime_type == "application/pdf":
#             text = extract_text_from_pdf(local_path)
#         elif mime_type == "application/vnd.google-apps.document":
#             text = extract_text_from_google_doc(file_id, file_name)
#         else:
#             print(f"Skipping unsupported file type: {mime_type}")
#             return None

#         if not text.strip():
#             print("No text found in file.")
#             return None

#         # Generate metadata using LLM
#         metadata_text = generate_file_metadata(text)

#         # Return structured metadata entry
#         return {
#             "id": file_id,
#             "name": file_name,
#             "mimeType": mime_type,
#             "modifiedTime": file.get("modifiedTime", ""),
#             "metadata": metadata_text
#         }

#     except Exception as e:
#         print(f"Error processing {file_name}: {e}")
#         return None

# # -----------------------------
# # Main orchestration
# # -----------------------------
# def main():
#     print("Listing files from Google Drive...")
#     files = list_files(page_size=100)
#     print(f"Found {len(files)} files")

#     all_metadata = {}
#     for f in files:
#         metadata_entry = process_file(f)
#         if metadata_entry:
#             all_metadata[f["id"]] = metadata_entry

#     # Save all metadata to JSON
#     with open(METADATA_FILE, "w", encoding="utf-8") as f:
#         json.dump(all_metadata, f, indent=2, ensure_ascii=False)

#     print(f"\n✅ Metadata saved to {METADATA_FILE}")
#     print("Done!")

# # -----------------------------
# # Run script
# # -----------------------------
# if __name__ == "__main__":
#     main()

import os
import json
from datetime import datetime

from app.drive.auth import get_drive_service
from app.drive.reader import download_file, extract_text_from_bytes

# ---------------- CONFIG ---------------- #

METADATA_FILE = "app/drive/metadata.json"
os.makedirs("app/drive", exist_ok=True)

# ---------------------------------------- #


def list_files(service):
    results = service.files().list(
        pageSize=100,
        fields="files(id, name, mimeType, modifiedTime)",
    ).execute()
    return results.get("files", [])


def classify_type(filename):
    name = filename.lower()
    if "resume" in name or "cv" in name:
        return "resume"
    if "invoice" in name:
        return "invoice"
    return "unknown"


def main():
    service = get_drive_service()
    files = list_files(service)

    all_metadata = []

    print(f"Found {len(files)} files in Drive")

    for f in files:
        print(f"Processing: {f['name']}")

        try:
            # ✅ Correct download (supports Google Docs)
            file_bytes = download_file(
                service,
                f["id"],
                f["mimeType"]
            )

            if not file_bytes:
                print("⚠️ Skipped (unsupported type)")
                continue

            # ✅ Correct text extraction
            text = extract_text_from_bytes(
                file_bytes,
                f["mimeType"]
            )

            metadata = {
                "file_id": f["id"],
                "name": f["name"],
                "mimeType": f["mimeType"],
                "modifiedTime": f["modifiedTime"],
                "type": classify_type(f["name"]),
                "summary": text[:500],
                "indexed_at": datetime.utcnow().isoformat()
            }

            all_metadata.append(metadata)

        except Exception as e:
            print("❌ Error:", e)

    with open(METADATA_FILE, "w", encoding="utf-8") as f:
        json.dump(all_metadata, f, indent=2, ensure_ascii=False)

    print(f"\n✅ Metadata written to {METADATA_FILE}")
    print(f"✅ Indexed {len(all_metadata)} files")


if __name__ == "__main__":
    main()
