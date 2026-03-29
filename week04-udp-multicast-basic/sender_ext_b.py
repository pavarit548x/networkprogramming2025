import socket
import time

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
ttl = bytes([1])
sock.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, ttl)

groups = [("224.1.1.1", 8000), ("224.1.1.2", 8000)]

print("[SENDER EXT B] Sending to multiple multicast groups...")
for i in range(1, 4):
    for grp, port in groups:
        message = f"Message #{i} for Group {grp}"
        sock.sendto(message.encode(), (grp, port))
        print(f"[SENDER EXT B] Sent to {grp}: {message}")
    time.sleep(1)
sock.close()
