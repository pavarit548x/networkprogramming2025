import socket
import time
from config import HOST, PORT, BUFFER_SIZE

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind((HOST, PORT))
server_socket.listen(1)
print(f"[SERVER EXT C] Listening on {HOST}:{PORT}")

try:
    while True:
        conn, addr = server_socket.accept()
        data = conn.recv(BUFFER_SIZE)
        print(f"[SERVER EXT C] Received message, delaying response for 5 seconds...")
        time.sleep(5)
        conn.sendall(b"Delayed ACK")
        conn.close()
except KeyboardInterrupt:
    server_socket.close()
    print("[SERVER EXT C] Shutting down")
