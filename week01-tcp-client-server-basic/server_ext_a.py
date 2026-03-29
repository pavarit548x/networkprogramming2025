import socket
from config import HOST, PORT, BUFFER_SIZE

# Step 1: Create a TCP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind((HOST, PORT))
server_socket.listen(1)
print(f"[SERVER EXT A] Listening on {HOST}:{PORT}")

try:
    while True:
        conn, addr = server_socket.accept()
        print(f"[SERVER EXT A] Connection from {addr}")
        data = conn.recv(BUFFER_SIZE)
        if data:
            message = data.decode()
            print(f"[SERVER EXT A] Received: {message}")
            reply = f"ACK (Sequential): {message}"
            conn.sendall(reply.encode())
        conn.close()
        print(f"[SERVER EXT A] Closed connection with {addr}")
except KeyboardInterrupt:
    server_socket.close()
    print("[SERVER EXT A] Server stopped")
