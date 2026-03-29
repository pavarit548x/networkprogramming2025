import socket
from config import HOST, PORT, BUFFER_SIZE

# Step 1: Create a TCP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Step 2: Bind to local address:port
server_socket.bind((HOST, PORT))

# Step 3: Listen (mark as willing to accept connections)
server_socket.listen(1)
print(f"[SERVER] Listening on {HOST}:{PORT}")

# Step 4: Accept a connection (BLOCKS until client arrives)
conn, addr = server_socket.accept()
print(f"[SERVER] Connection from {addr}")

# Step 5: Receive data
data = conn.recv(BUFFER_SIZE)
message = data.decode()
print(f"[SERVER] Received: {message}")

# Step 6: Send response
reply = f"ACK: {message}"
conn.sendall(reply.encode())

# Step 7: Close connection
conn.close()
server_socket.close()
print("[SERVER] Closed connection")