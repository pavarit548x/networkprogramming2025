import socket
import threading
import sys
import time

peer_id = int(sys.argv[1])
DISCOVERY_PORT = 8005
known_peers = set()

def discovery_listener():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    # Important for broadcast reception on Windows
    sock.bind(("", DISCOVERY_PORT))
    
    while True:
        try:
            data, addr = sock.recvfrom(1024)
            msg = data.decode()
            if msg.startswith("DISCOVER|"):
                found_id = int(msg.split("|")[1])
                if found_id != peer_id and found_id not in known_peers:
                    known_peers.add(found_id)
                    print(f"\n[DISCOVERY] Found peer {found_id} at {addr}. Known: {known_peers}")
                    print(f"Peer {peer_id}> ", end="", flush=True)
        except:
            break

def discovery_broadcaster():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
    
    while True:
        try:
            msg = f"DISCOVER|{peer_id}"
            sock.sendto(msg.encode(), ('<broadcast>', DISCOVERY_PORT))
            time.sleep(3)
        except:
            break

threading.Thread(target=discovery_listener, daemon=True).start()
threading.Thread(target=discovery_broadcaster, daemon=True).start()

print(f"[PEER {peer_id}] Starting Persistent Peer Discovery...")
try:
    while True:
        input(f"Peer {peer_id}> ")
except KeyboardInterrupt:
    print(f"[PEER {peer_id}] Shutting down")
