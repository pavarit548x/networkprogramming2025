import socket
from config import HOST, PORT, BUFFER_SIZE

# Step 1: Create a TCP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Step 2: Connect to server (BLOCKS until connection accepted)
client_socket.connect((HOST, PORT))

# Step 3: Send message
message = "Hello Server"
client_socket.sendall(message.encode())

# Step 4: Receive response
response = client_socket.recv(BUFFER_SIZE)
print(f"[CLIENT] Received: {response.decode()}")

# Step 5: Close connection
client_socket.close()