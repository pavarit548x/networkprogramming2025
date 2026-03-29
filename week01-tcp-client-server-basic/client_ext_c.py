import socket
from config import HOST, PORT, BUFFER_SIZE

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.settimeout(2.0)

try:
    print(f"[CLIENT EXT C] Connecting to {HOST}:{PORT}...")
    client_socket.connect((HOST, PORT))
    
    # Send message
    message = "Hello Server (Timeout)"
    client_socket.sendall(message.encode())
    
    # Receive response with timeout
    try:
        response = client_socket.recv(BUFFER_SIZE)
        print(f"[CLIENT EXT C] Received: {response.decode()}")
    except socket.timeout:
        print("[CLIENT EXT C] Server did not respond in time")

except ConnectionRefusedError:
    print(f"[CLIENT EXT C] Connection refused by {HOST}:{PORT}")
except Exception as e:
    print(f"[CLIENT EXT C] Error: {e}")
finally:
    client_socket.close()
