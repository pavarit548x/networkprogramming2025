import socket
from config import HOST, PORT, BUFFER_SIZE

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind((HOST, PORT))
server_socket.listen(1)
print(f"[SERVER EXT B] Listening on {HOST}:{PORT}")

try:
    while True:
        conn, addr = server_socket.accept()
        data = conn.recv(BUFFER_SIZE)
        message = data.decode().strip()
        
        if not message:
            conn.sendall(b"ERROR: Empty message")
            conn.close()
            continue
            
        if len(message) > 100:
            conn.sendall(b"ERROR: Message too long")
            conn.close()
            continue
            
        print(f"[SERVER EXT B] Valid message received: {message}")
        reply = f"ACK: {message}"
        conn.sendall(reply.encode())
        conn.close()
except KeyboardInterrupt:
    server_socket.close()
    print("[SERVER EXT B] Shutting down")
