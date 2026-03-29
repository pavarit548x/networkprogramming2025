import socket
import struct
from config import PORT, BUFFER_SIZE

GROUP2 = "224.1.1.2"

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind(("", PORT))

mreq = struct.pack("4sl", socket.inet_aton(GROUP2), socket.INADDR_ANY)
sock.setsockopt(socket.IPPROTO_IP, socket.IP_ADD_MEMBERSHIP, mreq)

print(f"[RECEIVER GRP2] Joined {GROUP2}:{PORT}")
try:
    while True:
        data, addr = sock.recvfrom(BUFFER_SIZE)
        print(f"[RECEIVER GRP2] {addr} -> {data.decode()}")
except KeyboardInterrupt:
    pass
finally:
    sock.close()
