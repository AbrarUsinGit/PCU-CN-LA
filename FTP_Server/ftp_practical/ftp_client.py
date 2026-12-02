"""Connect to the local FTP server, upload a file, and download it back."""
from ftplib import FTP
from pathlib import Path

HOST = "127.0.0.1"
PORT = 2121
USERNAME = "student"
PASSWORD = "1234"
LOCAL_FOLDER = Path(__file__).parent / "client_files"
UPLOAD_NAME = "sample.txt"
DOWNLOAD_NAME = "downloaded_sample.txt"


def main():
    LOCAL_FOLDER.mkdir(exist_ok=True)
    upload_path = LOCAL_FOLDER / UPLOAD_NAME
    download_path = LOCAL_FOLDER / DOWNLOAD_NAME
    upload_path.write_text("Hello from the FTP client!\n", encoding="utf-8")

    # Debug level 2 prints FTP commands and server replies for observation.
    with FTP() as ftp:
        ftp.set_debuglevel(2)
        ftp.connect(HOST, PORT, timeout=10)
        ftp.login(USERNAME, PASSWORD)
        print("\nFiles on server before upload:")
        ftp.retrlines("LIST")

        with upload_path.open("rb") as file:
            print(f"\nUploading {UPLOAD_NAME}...")
            ftp.storbinary(f"STOR {UPLOAD_NAME}", file)

        print("\nFiles on server after upload:")
        ftp.retrlines("LIST")

        with download_path.open("wb") as file:
            print(f"\nDownloading {UPLOAD_NAME}...")
            ftp.retrbinary(f"RETR {UPLOAD_NAME}", file.write)

        ftp.quit()

    print(f"\nDownloaded file saved to: {download_path}")
    print("Downloaded content:", download_path.read_text(encoding="utf-8").strip())


if __name__ == "__main__":
    main()
