import socket
import threading
import sys
from config import HOST, BASE_PORT, BUFFER_SIZE

peer_id = int(sys.argv[1])
PORT = BASE_PORT + peer_id
known_peers = set()

def listen():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.bind((HOST, PORT))
    sock.listen(5)
    print(f"\n[PEER {peer_id}] Listening on {PORT}")

    while True:
        conn, addr = sock.accept()
        data = conn.recv(BUFFER_SIZE)
        msg = data.decode()
        
        # Simple protocol: "ID|Message" to track who sent it
        if "|" in msg:
            sender_id, text = msg.split("|", 1)
            sender_id = int(sender_id)
            known_peers.add(sender_id)
            print(f"\n[PEER {peer_id}] From {sender_id}: {text}")
        else:
            print(f"\n[PEER {peer_id}] From {addr}: {msg}")
        conn.close()

def send_message(target_peer_id, message):
    target_port = BASE_PORT + target_peer_id
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.connect((HOST, target_port))
        sock.sendall(f"{peer_id}|{message}".encode())
        sock.close()
        known_peers.add(target_peer_id)
    except ConnectionRefusedError:
        print(f"[ERROR] Peer {target_peer_id} is offline")

def broadcast(message):
    print(f"[PEER {peer_id}] Broadcasting to {known_peers}")
    for p in list(known_peers):
        send_message(p, message)

threading.Thread(target=listen, daemon=True).start()

print("Commands: 'send <id> <msg>', 'bcast <msg>', 'list'")
while True:
    try:
        cmd = input(f"Peer {peer_id}> ").strip()
        if not cmd: continue
        parts = cmd.split(" ", 2)
        if parts[0] == "send" and len(parts) == 3:
            send_message(int(parts[1]), parts[2])
        elif parts[0] == "bcast" and len(parts) >= 2:
            broadcast(cmd.split(" ", 1)[1])
        elif parts[0] == "list":
            print(f"Known peers: {known_peers}")
    except Exception as e:
        print(f"Error: {e}")
