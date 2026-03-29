import socket
import time
from config import HOST, PORT, BUFFER_SIZE

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.settimeout(2)

message = "Message requiring ACK"
max_retries = 3

for attempt in range(max_retries):
    sock.sendto(message.encode(), (HOST, PORT))
    print(f"[SENDER EXT B] Sent (attempt {attempt + 1})")
    
    try:
        ack, addr = sock.recvfrom(BUFFER_SIZE)
        if ack.decode() == "ACK":
            print("[SENDER EXT B] ACK received!")
            break
    except socket.timeout:
        print("[SENDER EXT B] No ACK, retrying...")
sock.close()
