from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse

from app.search.file_search import find_best_file
from app.drive.sender import download_file

app = Flask(__name__)


@app.route("/whatsapp", methods=["POST"])
def whatsapp_reply():
    incoming_msg = request.form.get("Body", "").strip()

    response = MessagingResponse()

    file_info = find_best_file(incoming_msg)

    if not file_info:
        response.message("❌ No matching file found.")
        return str(response)

    file_path = download_file(
        file_info["file_id"],
        file_info["name"]
    )

    msg = response.message("✅ Here is your file:")
    msg.media(file_path)

    return str(response)


if __name__ == "__main__":
    app.run(port=5000)
