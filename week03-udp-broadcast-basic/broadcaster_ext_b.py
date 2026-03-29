import socket
import time
from config import PORT

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)

print("[BROADCASTER EXT B] Starting periodic broadcast (every 2 seconds)")
try:
    count = 1
    for _ in range(3): # Limit to 3 for the test
        message = f"Periodic Broadcast #{count}"
        sock.sendto(message.encode(), ('<broadcast>', PORT))
        print(f"[BROADCASTER EXT B] Sent: {message}")
        count += 1
        time.sleep(2)
except KeyboardInterrupt:
    pass
finally:
    sock.close()
    print("[BROADCASTER EXT B] Stopped")
