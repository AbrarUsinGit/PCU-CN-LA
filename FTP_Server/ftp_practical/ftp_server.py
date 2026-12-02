"""Small loopback FTP server for the networking practical."""
from pathlib import Path

from pyftpdlib.authorizers import DummyAuthorizer
from pyftpdlib.handlers import FTPHandler
from pyftpdlib.servers import FTPServer

HOST = "127.0.0.1"
PORT = 2121
FTP_FOLDER = Path(__file__).parent / "FTPShared"
USERNAME = "student"
PASSWORD = "1234"

FTP_FOLDER.mkdir(exist_ok=True)
authorizer = DummyAuthorizer()
authorizer.add_user(USERNAME, PASSWORD, str(FTP_FOLDER), perm="elradfmwMT")

handler = FTPHandler
handler.banner = "Experiment 09 FTP server ready"
handler.authorizer = authorizer
handler.passive_ports = range(30000, 30010)

server = FTPServer((HOST, PORT), handler)
print(f"FTP server listening at {HOST}:{PORT}")
print(f"Shared folder: {FTP_FOLDER}")
print("Press Ctrl+C to stop the server.")
server.serve_forever()

