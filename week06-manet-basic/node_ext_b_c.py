import socket
import threading
import random
import time
import sys
from config import HOST, BASE_PORT, BUFFER_SIZE, TTL

my_port = int(sys.argv[1]) if len(sys.argv) > 1 else BASE_PORT
neighbor_table = set()

# Extension C: Metrics
class MessageMetrics:
    def __init__(self):
        self.sent = 0
        self.delivered = 0
    def record_send(self): self.sent += 1
    def record_delivery(self): self.delivered += 1
    def success_rate(self):
        return self.delivered / self.sent if self.sent > 0 else 0

metrics = MessageMetrics()

# Extension B: Mobility
def simulate_mobility():
    global neighbor_table
    all_potential = [7020, 7021, 7022]
    while True:
        # Every 5 seconds, randomly select 1-2 neighbors
        neighbor_table = set(random.sample([p for p in all_potential if p != my_port], random.randint(1, 2)))
        print(f"\n[NODE {my_port}] Topology changed! New neighbors: {neighbor_table}")
        time.sleep(5)

def handle_incoming(conn, addr):
    try:
        data = conn.recv(BUFFER_SIZE).decode()
        if not data: return
        msg, ttl = data.split('|')
        ttl = int(ttl)
        print(f"\n[NODE {my_port}] Received: {msg} (TTL={ttl})")
        if ttl > 0 and random.random() < 0.6: # 60% probability
            forward_message(msg, ttl - 1, exclude=addr[1])
    except: pass
    finally:
        conn.close()

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, my_port))
    server.listen(10)
    print(f"[NODE {my_port}] Listening on {my_port} for neighbors...")
    while True:
        conn, addr = server.accept()
        threading.Thread(target=handle_incoming, args=(conn, addr), daemon=True).start()

def forward_message(message, ttl, exclude=None):
    for peer_port in list(neighbor_table):
        if peer_port == exclude: continue
        metrics.record_send()
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.5)
            s.connect((HOST, peer_port))
            s.sendall(f"{message}|{ttl}".encode())
            s.close()
            metrics.record_delivery()
        except Exception:
            pass

def periodically_report_metrics():
    while True:
        time.sleep(10)
        print(f"\n[NODE {my_port}] Delivery Metric: {metrics.success_rate():.1%} ({metrics.delivered}/{metrics.sent})")

if __name__ == "__main__":
    threading.Thread(target=start_server, daemon=True).start()
    threading.Thread(target=simulate_mobility, daemon=True).start()
    threading.Thread(target=periodically_report_metrics, daemon=True).start()
    
    # Send continuous test messages
    for i in range(1, 20):
        time.sleep(1.5)
        forward_message(f"Update {i} from {my_port}", TTL)
        
    time.sleep(2)
    print(f"\n[NODE {my_port}] Final Delivery Metric: {metrics.success_rate():.1%} ({metrics.delivered}/{metrics.sent})")
