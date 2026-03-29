import socket
import threading
import sys
from config import HOST, BASE_PORT, BUFFER_SIZE

peer_id = int(sys.argv[1])
PORT = BASE_PORT + peer_id

def listen():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.bind((HOST, PORT))
    sock.listen(5)
    print(f"\n[PEER {peer_id}] Listening on {PORT}")

    while True:
        conn, addr = sock.accept()
        data = conn.recv(BUFFER_SIZE)
        msg = data.decode()
        
        # Protocol: "RELAY|target_id|Message" or "MSG|text"
        if msg.startswith("RELAY|"):
            _, target_str, text = msg.split("|", 2)
            target = int(target_str)
            print(f"\n[PEER {peer_id}] Relaying message to {target}")
            send_message(target, f"MSG|[Relayed via {peer_id}] {text}")
        elif msg.startswith("MSG|"):
            print(f"\n[PEER {peer_id}] Received: {msg.split('|', 1)[1]}")
        else:
            print(f"\n[PEER {peer_id}] Received raw: {msg}")
        conn.close()

def send_message(target_peer_id, message):
    target_port = BASE_PORT + target_peer_id
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.connect((HOST, target_port))
        sock.sendall(message.encode())
        sock.close()
    except Exception as e:
        print(f"[ERROR] {e}")

threading.Thread(target=listen, daemon=True).start()

print("Commands: 'send <id> <msg>', 'relay <via_id> <target_id> <msg>'")
while True:
    try:
        cmd = input(f"Peer {peer_id}> ").strip()
        if not cmd: continue
        parts = cmd.split(" ", 3)
        if parts[0] == "send" and len(parts) >= 3:
            send_message(int(parts[1]), f"MSG|{parts[2]}")
        elif parts[0] == "relay" and len(parts) >= 4:
            via = int(parts[1])
            target = parts[2] # Keep as string for protocol
            msg = parts[3]
            send_message(via, f"RELAY|{target}|{msg}")
    except Exception as e:
        pass
