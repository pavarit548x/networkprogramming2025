import socket
from config import HOST, PORT

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

for i in range(100):
    message = f"Fast message {i}"
    sock.sendto(message.encode(), (HOST, PORT))
    if (i + 1) % 10 == 0:
        print(f"[SENDER EXT C] Sent {i + 1} messages")

sock.close()
