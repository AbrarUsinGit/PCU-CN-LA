import socket

HOST = "127.0.0.1"
PORT = 5000

message = input("Enter a message to send to the server: ")

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
    client_socket.connect((HOST, PORT))
    client_socket.sendall(message.encode("utf-8"))
    print("Message sent to the server.")

    reply = client_socket.recv(1024).decode("utf-8")
    print(f"Reply from server: {reply}")

print("Connection closed.")
