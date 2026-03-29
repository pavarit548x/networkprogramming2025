import socket
from config import PORT, BUFFER_SIZE

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
sock.settimeout(3)

message = "DISCOVERY: Who is online?"
sock.sendto(message.encode(), ('<broadcast>', PORT))
print("[BROADCASTER EXT A] Discovery message sent")

try:
    while True:
        data, addr = sock.recvfrom(BUFFER_SIZE)
        print(f"[BROADCASTER EXT A] Reply from {addr}: {data.decode()}")
except socket.timeout:
    print("[BROADCASTER EXT A] Discovery complete (timeout)")
finally:
    sock.close()
