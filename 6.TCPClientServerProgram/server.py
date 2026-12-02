import socket

HOST = "127.0.0.1"
PORT = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((HOST, PORT))
    server_socket.listen(1)
    print(f"Server listening on {HOST}:{PORT}")
    print("Waiting for a client connection...")

    connection, address = server_socket.accept()
    with connection:
        print(f"Connected by {address}")
        message = connection.recv(1024).decode("utf-8")
        print(f"Message from client: {message}")

        reply = "Message received by the server."
        connection.sendall(reply.encode("utf-8"))
        print(f"Reply sent: {reply}")

print("Connection closed.")
