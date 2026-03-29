import socket
import struct
import time
from config import MULTICAST_GROUP, PORT, BUFFER_SIZE

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind(("", PORT))

mreq = struct.pack("4sl", socket.inet_aton(MULTICAST_GROUP), socket.INADDR_ANY)

print(f"[RECEIVER EXT C] Joining {MULTICAST_GROUP}...")
sock.setsockopt(socket.IPPROTO_IP, socket.IP_ADD_MEMBERSHIP, mreq)

for i in range(3):
    data, addr = sock.recvfrom(BUFFER_SIZE)
    print(f"[RECEIVER EXT C] Received while JOINED: {data.decode()}")

print(f"[RECEIVER EXT C] Leaving {MULTICAST_GROUP} for 3 seconds...")
sock.setsockopt(socket.IPPROTO_IP, socket.IP_DROP_MEMBERSHIP, mreq)
time.sleep(3)

print(f"[RECEIVER EXT C] Re-joining {MULTICAST_GROUP}...")
sock.setsockopt(socket.IPPROTO_IP, socket.IP_ADD_MEMBERSHIP, mreq)
data, addr = sock.recvfrom(BUFFER_SIZE)
print(f"[RECEIVER EXT C] Received after RE-JOIN: {data.decode()}")

sock.close()
