import socket
import threading
import random
import time
import sys
from config import HOST, BASE_PORT, BUFFER_SIZE, FORWARD_PROBABILITY, TTL

# Accept port from command line to avoid config.py race conditions
my_port = int(sys.argv[1]) if len(sys.argv) > 1 else BASE_PORT
neighbor_table = set()

def discover_neighbors():
    neighbors = set()
    for port in range(7000, 7010):
        if port == my_port: continue
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.5)
            if s.connect_ex((HOST, port)) == 0:
                neighbors.add(port)
            s.close()
        except: pass
    return neighbors

def update_neighbors():
    global neighbor_table
    while True:
        new_neighbors = discover_neighbors()
        if new_neighbors != neighbor_table:
            print(f"\n[NODE {my_port}] Neighbors dynamically updated: {new_neighbors}")
            neighbor_table = new_neighbors
        time.sleep(5)

def handle_incoming(conn, addr):
    try:
        data = conn.recv(BUFFER_SIZE).decode()
        if not data: return
        msg, ttl = data.split('|')
        ttl = int(ttl)
        print(f"[NODE {my_port}] Received from {addr[1]}: {msg} (TTL={ttl})")
        if ttl > 0 and random.random() < FORWARD_PROBABILITY:
            forward_message(msg, ttl - 1, exclude=addr[1])
    except: pass
    finally:
        conn.close()

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, my_port))
    server.listen()
    print(f"[NODE {my_port}] Listening on {my_port} for neighbors...")
    while True:
        conn, addr = server.accept()
        threading.Thread(target=handle_incoming, args=(conn, addr), daemon=True).start()

def forward_message(message, ttl, exclude=None):
    for peer_port in list(neighbor_table):
        if peer_port == exclude: continue
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.connect((HOST, peer_port))
            s.sendall(f"{message}|{ttl}".encode())
            s.close()
        except ConnectionRefusedError:
            pass

if __name__ == "__main__":
    threading.Thread(target=start_server, daemon=True).start()
    threading.Thread(target=update_neighbors, daemon=True).start()
    
    time.sleep(1) # Let server start
    test_message = f"Discovery Hello from {my_port}"
    forward_message(test_message, TTL)
    
    while True:
        time.sleep(1)
