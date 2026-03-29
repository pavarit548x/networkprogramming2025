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
        try:
            conn, addr = sock.accept()
            data = conn.recv(BUFFER_SIZE)
            msg = data.decode()
            if msg.startswith("BYE|"):
                leaver = int(msg.split("|")[1])
                print(f"\n[PEER {peer_id}] Peer {leaver} has left the network. Removing from active list.")
                if leaver in known_peers:
                    known_peers.remove(leaver)
            else:
                sender_id, text = msg.split("|", 1)
                sender_id = int(sender_id)
                known_peers.add(sender_id)
                print(f"\n[PEER {peer_id}] From {sender_id}: {text}")
            conn.close()
        except:
            break

def send_message(target_peer_id, message):
    target_port = BASE_PORT + target_peer_id
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.connect((HOST, target_port))
        sock.sendall(message.encode())
        sock.close()
    except Exception as e:
        pass

def broadcast(message):
    for p in list(known_peers):
        send_message(p, message)

threading.Thread(target=listen, daemon=True).start()

print("Commands: 'send <id> <msg>', 'quit' for graceful shutdown")
try:
    while True:
        cmd = input(f"Peer {peer_id}> ").strip()
        if not cmd: continue
        parts = cmd.split(" ", 2)
        if parts[0] == "send" and len(parts) == 3:
            target = int(parts[1])
            send_message(target, f"{peer_id}|{parts[2]}")
            known_peers.add(target)
        elif parts[0] == "quit":
            print(f"[PEER {peer_id}] Initiating graceful shutdown...")
            broadcast(f"BYE|{peer_id}")
            print(f"[PEER {peer_id}] Sent BYE to {known_peers}")
            break
except KeyboardInterrupt:
    print(f"[PEER {peer_id}] Initiating graceful shutdown...")
    broadcast(f"BYE|{peer_id}")
    print(f"[PEER {peer_id}] Sent BYE to {known_peers}")
