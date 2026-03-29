import socket
from config import HOST, PORT, BUFFER_SIZE

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind((HOST, PORT))

received_ids = set()

print(f"[RECEIVER EXT A] Listening on {HOST}:{PORT}")
try:
    while True:
        data, addr = sock.recvfrom(BUFFER_SIZE)
        msg_id, text = data.decode().split('|', 1)
        msg_id = int(msg_id)
        
        if msg_id in received_ids:
            print(f"[RECEIVER EXT A] Duplicate: {msg_id}")
        else:
            received_ids.add(msg_id)
            print(f"[RECEIVER EXT A] New: {msg_id} -> {text}")
except KeyboardInterrupt:
    sock.close()
    print("[RECEIVER EXT A] Shutting down")
