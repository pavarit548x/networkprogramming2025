import socket
from config import HOST, PORT, BUFFER_SIZE

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))

messages = [
    "Hello, can you help?",
    "I have a problem with my account",
    "Thank you, goodbye"
]

for message in messages:
    print(f"[CHAT CLIENT] Sending: {message}")
    client_socket.sendall(message.encode())
    response = client_socket.recv(BUFFER_SIZE)
    print(f"[CHAT CLIENT] {response.decode()}")

client_socket.close()
