import socket
import time
from config import MULTICAST_GROUP, PORT

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)

# Set TTL=1 (local network data stream)
ttl = bytes([1])
sock.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, ttl)

print(f"[SENDER EXT A] Starting multicast stream to {MULTICAST_GROUP}:{PORT}")
try:
    count = 1
    for _ in range(3): # Limit to 3 for test
        message = f"Stream Packet #{count}"
        sock.sendto(message.encode(), (MULTICAST_GROUP, PORT))
        print(f"[SENDER EXT A] Streamed: {message}")
        count += 1
        time.sleep(2)
except KeyboardInterrupt:
    pass
finally:
    sock.close()
    print("[SENDER EXT A] Stream stopped")
