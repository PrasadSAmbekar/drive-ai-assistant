# from google.oauth2.credentials import Credentials
# from google_auth_oauthlib.flow import InstalledAppFlow
# from google.auth.transport.requests import Request
# from googleapiclient.discovery import build
# import os

# SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]

# def get_drive_service():
#     creds = None
#     token_path = "app/drive/token.json"
#     creds_path = "app/drive/credentials.json"

#     if os.path.exists(token_path):
#         creds = Credentials.from_authorized_user_file(token_path, SCOPES)

#     if not creds or not creds.valid:
#         if creds and creds.expired and creds.refresh_token:
#             creds.refresh(Request())
#         else:
#             flow = InstalledAppFlow.from_client_secrets_file(
#                 creds_path, SCOPES
#             )
#             creds = flow.run_local_server(port=0)

#         with open(token_path, "w") as token:
#             token.write(creds.to_json())

#     service = build("drive", "v3", credentials=creds)
#     return service


from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build
import os

# --------------------------------------------------
# CONFIG
# --------------------------------------------------

SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]

SERVICE_ACCOUNT_FILE = os.getenv(
    "GOOGLE_APPLICATION_CREDENTIALS",
    "credentials.json"   # path to your service account json
)

# --------------------------------------------------
# CREATE DRIVE SERVICE (EXPORT THIS)
# --------------------------------------------------

credentials = Credentials.from_service_account_file(
    SERVICE_ACCOUNT_FILE,
    scopes=SCOPES
)

drive_service = build(
    "drive",
    "v3",
    credentials=credentials,
    cache_discovery=False
)
