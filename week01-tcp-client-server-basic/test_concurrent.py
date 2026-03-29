# test_concurrent.py
import threading
import socket
from config import HOST, PORT, BUFFER_SIZE

def send_message(msg):
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((HOST, PORT))
    client_socket.sendall(msg.encode())
    response = client_socket.recv(BUFFER_SIZE)
    client_socket.close()

def test_concurrent_connections():
    threads = []
    for i in range(5):
        t = threading.Thread(target=send_message, args=(f"Concurrent Client {i}",))

if __name__ == "__main__":
    threads = []
    for i in range(5):
        t = threading.Thread(target=send_message, args=(f"Concurrent Client {i}",))
        threads.append(t)
        t.start()
    
    for t in threads:
        t.join()
