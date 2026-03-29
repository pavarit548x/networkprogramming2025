import socket
from config import PORT, BUFFER_SIZE

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind(("", PORT))

print(f"[LISTENER EXT A] Listening for broadcast on port {PORT}")
try:
    while True:
        data, addr = sock.recvfrom(BUFFER_SIZE)
        message = data.decode()
        print(f"[LISTENER EXT A] From {addr}: {message}")
        if "DISCOVERY" in message:
            print(f"[LISTENER EXT A] Replying directly to {addr}")
            sock.sendto(b"DISCOVERY_REPLY: I am here!", addr)
except KeyboardInterrupt:
    sock.close()
    print("[LISTENER EXT A] Shutdown")
