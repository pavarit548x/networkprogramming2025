import socket
from config import HOST, PORT, BUFFER_SIZE

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind((HOST, PORT))

print(f"[RECEIVER EXT B] Listening on {HOST}:{PORT}")
try:
    while True:
        data, addr = sock.recvfrom(BUFFER_SIZE)
        print(f"[RECEIVER EXT B] Received: {data.decode()}")
        sock.sendto(b"ACK", addr)
except KeyboardInterrupt:
    sock.close()
    print("[RECEIVER EXT B] Shutting down")
