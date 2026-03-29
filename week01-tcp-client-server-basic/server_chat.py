import socket
import time
from config import HOST, PORT, BUFFER_SIZE

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind((HOST, PORT))
server_socket.listen(1)
print(f"[CHAT SERVER] Listening on {HOST}:{PORT}")

try:
    conn, addr = server_socket.accept()
    print(f"[CHAT SERVER] @{time.strftime('%H:%M:%S')} Connection from {addr}")

    while True:
        data = conn.recv(BUFFER_SIZE)
        if not data:
            break
        
        message = data.decode()
        timestamp = time.strftime('%H:%M:%S')
        print(f"[CHAT SERVER] @{timestamp} Client: {message}")
        
        reply = f"[ACK @{timestamp}] {message}"
        conn.sendall(reply.encode())

    conn.close()
    server_socket.close()
except KeyboardInterrupt:
    server_socket.close()
