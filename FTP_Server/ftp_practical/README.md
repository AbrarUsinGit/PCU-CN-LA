# Experiment No. 09 — FTP file transfer

## Aim
Set up an FTP server and client, transfer a file, and observe FTP commands and replies.

## Requirements
Python 3. Install the server library from this folder:

```powershell
python -m pip install -r requirements.txt
```

## Run the practical
Open two terminals in this folder.

1. Start the FTP server:
   ```powershell
   python ftp_server.py
   ```
2. Run the client in the second terminal:
   ```powershell
   python ftp_client.py
   ```

The client logs in as `student` with password `1234`, lists the server folder, uploads `sample.txt`, lists again, downloads the file, then quits. The server stores transferred files in `FTPShared`; the client stores its local files in `client_files`.

The server listens only on `127.0.0.1` (this computer) at port `2121`. Passive data connections use ports `30000–30009`. This is a local classroom demonstration; the demo credentials and standard FTP are not suitable for sending sensitive information over a network.

## Wireshark observation
1. Start a capture on the loopback interface before running the client. On Windows, select the loopback capture interface (Npcap Loopback Adapter).
2. Use this display filter:
   ```
   tcp.port == 2121 || tcp.port >= 30000 && tcp.port <= 30009
   ```
3. Run the client, then stop the capture. The control connection uses port 2121; passive-mode file and directory data uses one of the configured ports 30000–30009.
4. Inspect the control stream. You should see commands such as `USER`, `PASS`, `LIST`, `STOR`, `RETR`, and `QUIT`, with replies such as `220`, `331`, `230`, `150`, `226`, and `221`. The client also prints command/reply debugging in its terminal.

## Observation table

| FTP command/reply | Meaning |
|---|---|
| `220` | Server ready |
| `USER` then `331` | Username accepted; password requested |
| `PASS` then `230` | Login successful |
| `LIST` / `150` / `226` | Directory listing transfer started and completed |
| `STOR` / `150` / `226` | Upload started and completed |
| `RETR` / `150` / `226` | Download started and completed |
| `QUIT` / `221` | Session closed |

## Analysis and conclusion
FTP uses a TCP control connection for commands and replies and a separate data connection for directory listings and file contents. In this practical, passive mode lets the client establish the data connection. The capture and client debug output show the command/reply sequence and the successful upload and download. Traditional FTP sends credentials and data without encryption; use this loopback demo only.
