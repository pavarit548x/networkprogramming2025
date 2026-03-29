import socket
import time
from config import MULTICAST_GROUP, PORT

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
ttl = bytes([1])
sock.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, ttl)

print(f"[SENDER EXT C] Starting continuous multicast stream to {MULTICAST_GROUP}:{PORT}")
try:
    for count in range(1, 11):
        message = f"Continuous Stream Packet #{count}"
        sock.sendto(message.encode(), (MULTICAST_GROUP, PORT))
        print(f"[SENDER EXT C] Streamed: {message}")
        time.sleep(1)
except KeyboardInterrupt:
    pass
finally:
    sock.close()
    print("[SENDER EXT C] Stream stopped")
