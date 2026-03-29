import socket
from config import HOST, PORT, BUFFER_SIZE

def send_test_msg(msg):
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((HOST, PORT))
    client_socket.sendall(msg.encode())
    response = client_socket.recv(BUFFER_SIZE)
    print(f"[CLIENT EXT B] Received: {response.decode()}")
    client_socket.close()

# Test 1: Empty message
try:
    print("Sending empty message...")
    send_test_msg("")
except Exception as e:
    print(e)

# Test 2: Too long message
print("Sending too long message...")
send_test_msg("A" * 150)

# Test 3: Valid message
print("Sending valid message...")
send_test_msg("Valid message")
