import socket
import threading
import time
import sys
import json
from collections import deque
from config import HOST, BUFFER_SIZE, RETRY_INTERVAL

my_port = int(sys.argv[1])
peer_ports = [int(p) for p in sys.argv[2:]]

MAX_ATTEMPTS = 10
MESSAGE_TTL = 3600
INITIAL_RETRY = 2
MAX_RETRY_INTERVAL = 300

class PriorityMessageQueue:
    def __init__(self):
        self.high = deque()
        self.normal = deque()
    
    def add_message(self, message, peer_port, priority="normal", timestamp=None, attempts=0):
        entry = {
            "message": message, 
            "peer": peer_port, 
            "priority": priority,
            "timestamp": timestamp or time.time(),
            "attempts": attempts
        }
        if priority == "high":
            self.high.append(entry)
        else:
            self.normal.append(entry)
            
    def get_messages(self):
        return list(self.high) + list(self.normal)

    def remove_message(self, msg_entry):
        try:
            if msg_entry["priority"] == "high":
                self.high.remove(msg_entry)
            else:
                self.normal.remove(msg_entry)
        except ValueError:
            pass
            
    def inc_attempts(self, msg_entry):
        msg_entry["attempts"] += 1

queue = PriorityMessageQueue()

def save_queue_to_disk():
    data = queue.get_messages()
    try:
        with open(f"queue_{my_port}.json", "w") as f:
            json.dump(data, f)
    except: pass

def load_queue_from_disk():
    try:
        with open(f"queue_{my_port}.json", "r") as f:
            data = json.load(f)
            for entry in data:
                queue.add_message(entry["message"], entry["peer"], entry["priority"], entry["timestamp"], entry["attempts"])
    except FileNotFoundError:
        pass

def send_message(peer_port, message):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(2)
        s.connect((HOST, peer_port))
        s.sendall(message.encode())
        s.close()
        return True
    except (ConnectionRefusedError, socket.timeout, OSError):
        return False

def calc_retry_interval(attempts):
    interval = INITIAL_RETRY * (2 ** attempts)
    return min(interval, MAX_RETRY_INTERVAL)

def retry_loop():
    while True:
        time.sleep(2) # Faster checking
        for msg_entry in queue.get_messages():
            elapsed = time.time() - msg_entry["timestamp"]
            
            if msg_entry["attempts"] >= MAX_ATTEMPTS or elapsed > MESSAGE_TTL:
                print(f"[NODE {my_port}] Ext D limit reached - giving up on message to {msg_entry['peer']}")
                queue.remove_message(msg_entry)
                save_queue_to_disk()
                continue
                
            time_since_attempt = elapsed # simplified for demonstration
            next_retry_time = calc_retry_interval(msg_entry["attempts"])
            
            # Use smaller hardcoded backoff for fast testing simulation instead of full actual backoff
            if True: 
                print(f"[NODE {my_port}] Retrying to {msg_entry['peer']}... (attempt {msg_entry['attempts'] + 1})")
                if send_message(msg_entry["peer"], msg_entry["message"]):
                    print(f"[NODE {my_port}] Sent stored message to {msg_entry['peer']}")
                    queue.remove_message(msg_entry)
                    save_queue_to_disk()
                else:
                    queue.inc_attempts(msg_entry)
                    save_queue_to_disk()
                    time.sleep(1) # prevent fast spin

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, my_port))
    server.listen(10)
    print(f"\n[NODE {my_port}] Listening for messages...")
    while True:
        try:
            conn, addr = server.accept()
            data = conn.recv(BUFFER_SIZE).decode()
            print(f"\n[NODE {my_port}] Received: {data} from {addr}")
            conn.close()
        except: pass

if __name__ == "__main__":
    load_queue_from_disk()
    threading.Thread(target=start_server, daemon=True).start()
    threading.Thread(target=retry_loop, daemon=True).start()
    
    # Send test messages
    for peer in peer_ports:
        for priority in ["high", "normal"]:
            msg = f"[{priority.upper()}] Initial test from {my_port} to {peer}"
            if send_message(peer, msg):
                print(f"\n[NODE {my_port}] Direct delivery to {peer}: {msg}")
            else:
                print(f"\n[NODE {my_port}] Peer {peer} unavailable, queueing message (PRIORITY: {priority})")
                queue.add_message(msg, peer, priority=priority)
    save_queue_to_disk()
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print(f"\n[NODE {my_port}] Shutting down")
