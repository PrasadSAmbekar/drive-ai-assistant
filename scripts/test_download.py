from app.drive.sender import download_file

path = download_file("FILE_ID_HERE", "test.pdf")
print("Downloaded:", path)
