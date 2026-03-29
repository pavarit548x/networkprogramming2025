import socket
from config import PORT

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)

# Using a generic local subnet broadcast address for demonstration.
# In a real scenario, this would match the network's subnet mask.
SUBNET_BROADCAST = '127.255.255.255' 

message = "SUBNET BROADCAST: Hello Local Subnet!"
sock.sendto(message.encode(), (SUBNET_BROADCAST, PORT))
print(f"[BROADCASTER EXT C] Message sent to subnet {SUBNET_BROADCAST}")
sock.close()
