import socket
from config import HOST, PORT

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

for i in range(5):
    message = f"{i}|Message {i}"
    sock.sendto(message.encode(), (HOST, PORT))
    print(f"[SENDER EXT A] Sent: {i}")

sock.close()
