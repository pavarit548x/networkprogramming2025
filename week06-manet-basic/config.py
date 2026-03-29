#Step 0: Shared Configuration
# config.py
HOST = "127.0.0.1"
BASE_PORT = 7002
BUFFER_SIZE = 1024
NEIGHBORS = [7000, 7001, 7002]  # Know about each other for the test, filtering out self happens in forward
FORWARD_PROBABILITY = 1.0  # 100% chance to forward for Test 1
TTL = 3  # Max hops for message
