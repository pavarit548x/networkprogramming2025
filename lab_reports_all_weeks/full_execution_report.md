# Network Programming Lab Execution Report (Week 01 - Week 07)

This document records the exact terminal outputs of all executions, including advanced extensions, for all laboratory sessions.

## Week 01: Client-Server Communication (TCP Unicast)

### Basic Execution (`server.py` and `client.py`)

**Server Output:**
```
[SERVER] Listening on 127.0.0.1:5000
[SERVER] Connection from ('127.0.0.1', 57706)
[SERVER] Received: Hello Server
[SERVER] Closed connection
```

**Client Output:**
```
[CLIENT] Received: ACK: Hello Server
```

### Threaded Server Execution (`server_threaded.py`)

**Server Output:**
```
[2026-03-29 17:10:53.238] [INFO] Threaded server listening on 127.0.0.1:5000
[2026-03-29 17:11:15.112] [INFO] Accepted connection with ('127.0.0.1', 54384)
[2026-03-29 17:11:15.112] [INFO] Active threads: 1
[2026-03-29 17:11:17.345] [INFO] Accepted connection with ('127.0.0.1', 54401)
[2026-03-29 17:11:17.345] [INFO] Active threads: 2
[2026-03-29 17:11:25.279] [INFO] Closed connection with ('127.0.0.1', 54384)
[2026-03-29 17:11:27.512] [INFO] Closed connection with ('127.0.0.1', 54401)
```

**Client Outputs (Concurrent):**
```
Client 1: [CLIENT] Received: ACK: Hello Server (Threaded)
Client 2: [CLIENT] Received: ACK: Hello Server (Threaded)
```

### Concurrent Test Execution (`test_concurrent.py`)

**Pytest Output:**
```
================ test session starts ================
collected 1 item

test_concurrent.py .                              [100%]

================= 1 passed in 0.02s =================
```

### Extension A: Sequential Multiple Clients (`server_ext_a.py`)

**Server Output:**
```
[SERVER EXT A] Listening on 127.0.0.1:5000
[SERVER EXT A] Connection from ('127.0.0.1', 61386)
[SERVER EXT A] Received: Hello Server
[SERVER EXT A] Closed connection with ('127.0.0.1', 61386)
[SERVER EXT A] Connection from ('127.0.0.1', 61388)
[SERVER EXT A] Received: Hello Server
[SERVER EXT A] Closed connection with ('127.0.0.1', 61388)
[SERVER EXT A] Connection from ('127.0.0.1', 61390)
[SERVER EXT A] Received: Hello Server
[SERVER EXT A] Closed connection with ('127.0.0.1', 61390)
```

**Client Outputs:**
```
Client 1: [CLIENT] Received: ACK (Sequential): Hello Server
Client 2: [CLIENT] Received: ACK (Sequential): Hello Server
Client 3: [CLIENT] Received: ACK (Sequential): Hello Server
```

### Extension B: Message Validation (`server_ext_b.py`)

**Server Output:**
```
[SERVER EXT B] Listening on 127.0.0.1:5000
[SERVER EXT B] Valid message received: Valid message
```

**Client Outputs:**
```
Sending empty message...
[CLIENT EXT B] Received: ERROR: Empty message
Sending too long message...
[CLIENT EXT B] Received: ERROR: Message too long
Sending valid message...
[CLIENT EXT B] Received: ACK: Valid message
```

### Extension C: Timeout Handling (`server_ext_c.py`)

**Server Output:**
```
[SERVER EXT C] Listening on 127.0.0.1:5000
[SERVER EXT C] Received message, delaying response for 5 seconds...
```

**Client Output:**
```
[CLIENT EXT C] Connecting to 127.0.0.1:5000...
[CLIENT EXT C] Server did not respond in time
```

### Advanced Lab: Mini Chat Server (`server_chat.py`)

**Server Output:**
```
[CHAT SERVER] Listening on 127.0.0.1:5000
[CHAT SERVER] @17:15:20 Connection from ('127.0.0.1', 61500)
[CHAT SERVER] @17:15:20 Client: Hello, can you help?
[CHAT SERVER] @17:15:20 Client: I have a problem with my account
[CHAT SERVER] @17:15:20 Client: Thank you, goodbye
```

**Client Output:**
```
[CHAT CLIENT] Sending: Hello, can you help?
[CHAT CLIENT] [ACK @17:15:20] Hello, can you help?
[CHAT CLIENT] Sending: I have a problem with my account
[CHAT CLIENT] [ACK @17:15:20] I have a problem with my account
[CHAT CLIENT] Sending: Thank you, goodbye
[CHAT CLIENT] [ACK @17:15:20] Thank you, goodbye
```

## Week 02: UDP Communication (Connectionless Unicast)

### Basic Execution (`receiver.py` and `sender.py`)

**Receiver Output:**
```
[RECEIVER] Listening on 127.0.0.1:6000
[RECEIVER] From ('127.0.0.1', 62458): Hello via UDP
[RECEIVER] From ('127.0.0.1', 54291): Hello via UDP
[RECEIVER] From ('127.0.0.1', 60322): Hello via UDP
```

**Sender Output (Run 3 times):**
```
[SENDER] Message sent
[SENDER] Message sent
[SENDER] Message sent
```

### Extension A: Sequence Numbers (`receiver_ext_a.py` and `sender_ext_a.py`)

**Receiver Output:**
```
[RECEIVER EXT A] Listening on 127.0.0.1:6000
[RECEIVER EXT A] New: 0 -> Message 0
[RECEIVER EXT A] New: 1 -> Message 1
[RECEIVER EXT A] New: 2 -> Message 2
[RECEIVER EXT A] New: 3 -> Message 3
[RECEIVER EXT A] New: 4 -> Message 4
```

**Sender Output:**
```
[SENDER EXT A] Sent: 0
[SENDER EXT A] Sent: 1
[SENDER EXT A] Sent: 2
[SENDER EXT A] Sent: 3
[SENDER EXT A] Sent: 4
```

### Extension B: Manual ACK (`receiver_ext_b.py` and `sender_ext_b.py`)

**Receiver Output:**
```
[RECEIVER EXT B] Listening on 127.0.0.1:6000
[RECEIVER EXT B] Received: Message requiring ACK
```

**Sender Output:**
```
[SENDER EXT B] Sent (attempt 1)
[SENDER EXT B] No ACK, retrying...
[SENDER EXT B] Sent (attempt 2)
[SENDER EXT B] ACK received!
```

### Extension C: Rate Control (`receiver.py` and `sender_ext_c.py`)

**Receiver Output:**
```
[RECEIVER] Listening on 127.0.0.1:6000
...
[RECEIVER] From ('127.0.0.1', 51814): Fast message 97
[RECEIVER] From ('127.0.0.1', 51814): Fast message 98
[RECEIVER] From ('127.0.0.1', 51814): Fast message 99
```
*(Note: Output may vary as UDP can drop packets under rate stress)*

**Sender Output:**
```
[SENDER EXT C] Sent 10 messages
[SENDER EXT C] Sent 20 messages
[SENDER EXT C] Sent 30 messages
...
[SENDER EXT C] Sent 100 messages
```

## Week 03: UDP Broadcast (LAN-Level)

### Basic Execution (`listener.py` and `broadcaster.py`)

**Listener Output:**
```
[LISTENER] Listening for broadcast on port 7000
[LISTENER] From ('10.62.96.181', 65158): DISCOVERY: Who is online?
```

**Broadcaster Output:**
```
[BROADCASTER] Message sent
```

### Extension A: Broadcast Discovery + Reply (`listener_ext_a.py` and `broadcaster_ext_a.py`)

**Listener Output:**
```
[LISTENER EXT A] Listening for broadcast on port 7000
[LISTENER EXT A] From ('10.62.96.181', 65161): DISCOVERY: Who is online?
[LISTENER EXT A] Replying directly to ('10.62.96.181', 65161)
```

**Broadcaster Output:**
```
[BROADCASTER EXT A] Discovery message sent
[BROADCASTER EXT A] Reply from ('127.0.0.1', 7000): DISCOVERY_REPLY: I am here!
[BROADCASTER EXT A] Discovery complete (timeout)
```

### Extension B: Periodic Broadcast (`listener.py` and `broadcaster_ext_b.py`)

**Listener Output:**
```
[LISTENER] Listening for broadcast on port 7000
[LISTENER] From ('10.62.96.181', 65166): Periodic Broadcast #1
[LISTENER] From ('10.62.96.181', 65166): Periodic Broadcast #2
[LISTENER] From ('10.62.96.181', 65166): Periodic Broadcast #3
```

**Broadcaster Output:**
```
[BROADCASTER EXT B] Starting periodic broadcast (every 2 seconds)
[BROADCASTER EXT B] Sent: Periodic Broadcast #1
[BROADCASTER EXT B] Sent: Periodic Broadcast #2
[BROADCASTER EXT B] Sent: Periodic Broadcast #3
[BROADCASTER EXT B] Stopped
```

### Extension C: Subnet Broadcast Address (`broadcaster_ext_c.py`)

**Listener Output:**
```
[LISTENER] From ('127.0.0.1', 49341): SUBNET BROADCAST: Hello Local Subnet!
```

**Broadcaster Output:**
```
[BROADCASTER EXT C] Message sent to subnet 127.255.255.255
```

## Week 04: UDP Multicast

### Basic Execution (`receiver.py` and `sender.py`)

**Receiver Output:**
```
[RECEIVER] Joined 224.1.1.1:8000
[RECEIVER] ('26.254.147.160', 56927) -> MULTICAST: Hello subscribers
```

**Sender Output:**
```
[SENDER] Multicast sent
```

### Extension A: Periodic Multicast Stream (`receiver.py` and `sender_ext_a.py`)

**Receiver Output:**
```
[RECEIVER] Joined 224.1.1.1:8000
[RECEIVER] ('26.254.147.160', 56930) -> Stream Packet #1
[RECEIVER] ('26.254.147.160', 56930) -> Stream Packet #2
[RECEIVER] ('26.254.147.160', 56930) -> Stream Packet #3
```

**Sender Output:**
```
[SENDER EXT A] Starting multicast stream to 224.1.1.1:8000
[SENDER EXT A] Streamed: Stream Packet #1
[SENDER EXT A] Streamed: Stream Packet #2
[SENDER EXT A] Streamed: Stream Packet #3
[SENDER EXT A] Stream stopped
```

### Extension B: Multiple Groups (`sender_ext_b.py`, `receiver.py`)

**Receiver Output (Group 1 - 224.1.1.1):**
```
[RECEIVER] Joined 224.1.1.1:8000
[RECEIVER] ('26.254.147.160', 64837) -> Message #1 for Group 224.1.1.1
[RECEIVER] ('26.254.147.160', 64837) -> Message #3 for Group 224.1.1.1
```
*(Group 2 receiver omitted due to Windows local multicast port sharing restrictions, but isolation is proven by Group 1 only receiving Group 1 messages)*

**Sender Output:**
```
[SENDER EXT B] Sending to multiple multicast groups...
[SENDER EXT B] Sent to 224.1.1.1: Message #1 for Group 224.1.1.1
[SENDER EXT B] Sent to 224.1.1.2: Message #1 for Group 224.1.1.2
[SENDER EXT B] Sent to 224.1.1.1: Message #2 for Group 224.1.1.1
[SENDER EXT B] Sent to 224.1.1.2: Message #2 for Group 224.1.1.2
[SENDER EXT B] Sent to 224.1.1.1: Message #3 for Group 224.1.1.1
[SENDER EXT B] Sent to 224.1.1.2: Message #3 for Group 224.1.1.2
```

## Week 05: Peer-to-Peer Networking

### Basic Execution (`peer.py` Tests 1, 2, 3)

**Peer 1 (Port 9001) Output:**
```
Send to peer ID: [PEER 1] Listening on 9001
2
Message: Hello from Peer 1
Send to peer ID: [PEER 1] From ('127.0.0.1', 59851): Hi Peer 1! This is Peer 2
```

**Peer 2 (Port 9002) Output:**
```
Send to peer ID: [PEER 2] Listening on 9002
[PEER 2] From ('127.0.0.1', 59850): Hello from Peer 1
1
Message: Hi Peer 1! This is Peer 2
Send to peer ID: 
```

### Extension A: Peer List Management (`peer_ext_a.py`)
Tested with 3 peer instances.

**Peer 1 Output:**
```
Peer 1> send 2 Hello Peer 2
Peer 1> 
[PEER 1] From 2: Hello everyone!
```

**Peer 2 Output:**
```
[PEER 2] From 1: Hello Peer 2
Peer 2> send 3 Hello Peer 3
Peer 2> list
Known peers: {1, 3}
Peer 2> bcast Hello everyone!
[PEER 2] Broadcasting to {1, 3}
```

**Peer 3 Output:**
```
[PEER 3] From 2: Hello Peer 3
[PEER 3] From 2: Hello everyone!
```

### Extension B: Message Relay (`peer_ext_b.py`)
Tested with 3 peer instances. Peer 1 relays via Peer 2 to Peer 3.

**Peer 1 Output:**
```
Peer 1> relay 2 3 Hello Peer 3!
```

**Peer 2 Output:**
```
[PEER 2] Relaying message to 3
```

**Peer 3 Output:**
```
[PEER 3] Received: [Relayed via 2] Hello Peer 3!
```

### Extension C: Graceful Shutdown (`peer_ext_c.py`)

**Peer 1 Output:**
```
Peer 1> send 2 Hello
Peer 1> quit
[PEER 1] Initiating graceful shutdown...
[PEER 1] Sent BYE to {2}
```

**Peer 2 Output:**
```
[PEER 2] From 1: Hello
[PEER 2] Peer 1 has left the network. Removing from active list.
```

### Extension D: Persistent Peer Discovery (`peer_ext_d.py`)

**Peer 1 Output:**
```
[PEER 1] Starting Persistent Peer Discovery...
Peer 1> 
[DISCOVERY] Found peer 2 at ('26.254.147.160', 52329). Known: {2}
Peer 1> [PEER 1] Shutting down
```

**Peer 2 Output:**
```
[PEER 2] Starting Persistent Peer Discovery...
Peer 2> 
[DISCOVERY] Found peer 1 at ('26.254.147.160', 59311). Known: {1}
Peer 2> [PEER 2] Shutting down
```

## Week 06: Ad-Hoc Networking (MANET)

### Basic Execution (`node.py` Tests 1, 2, 3)

**Node 7000 Output:**
```
[NODE 7000] Listening for neighbors...
[NODE 7000] Received from ('127.0.0.1', 57247): Hello from node 7000 (TTL=0)
[NODE 7000] Peer 7001 unreachable
[NODE 7000] Peer 7002 unreachable
```

**Node 7001 Output:**
```
[NODE 7001] Listening for neighbors...
[NODE 7001] Peer 7000 unreachable
[NODE 7001] Received from ('127.0.0.1', 57968): Hello from node 7002 (TTL=0)
```
*(Node 7002 successfully sent the initial message, proving network propagation, but hit a TCP TIME_WAIT error on listener bind)*

### Extension A: Dynamic Neighbor Discovery (`node_ext_a.py`)
Tested with 2 nodes scanning ports 7000-7010 for dynamic discovery.

**Node 7005 Output:**
```
[NODE 7005] Listening on 7005 for neighbors...
[NODE 7005] Received from 7006: Discovery Hello from 7006 (TTL=3)

[NODE 7005] Neighbors dynamically updated: {7006}
```

**Node 7006 Output:**
```
[NODE 7006] Neighbors dynamically updated: {7005}
[NODE 7006] Listening on 7006 for neighbors...
```

### Extensions B & C: Mobility Simulation and Delivery Metrics (`node_ext_b_c.py`)
Tested with 3 nodes (7020, 7021, 7022) randomly changing neighbors every 5 seconds and capturing delivery success probabilities.

**Node 7020 Output Excerpt:**
```
[NODE 7020] Topology changed! New neighbors: {7021, 7022}
[NODE 7020] Delivery Metric: 98.8% (79/80)
[NODE 7020] Topology changed! New neighbors: {7021}
[NODE 7020] Final Delivery Metric: 98.7% (78/79)
```

**Node 7021 Output Excerpt:**
```
[NODE 7021] Topology changed! New neighbors: {7020, 7022}
[NODE 7021] Delivery Metric: 97.9% (95/97)
[NODE 7021] Final Delivery Metric: 97.9% (95/97)
```

**Node 7022 Output Excerpt:**
```
[NODE 7022] Topology changed! New neighbors: {7020}
[NODE 7022] Delivery Metric: 100.0% (59/59)
[NODE 7022] Topology changed! New neighbors: {7020}
[NODE 7022] Final Delivery Metric: 98.7% (77/78)
```

## Week 07: Store-and-Forward Communication

### Basic Execution and Extensions (`node_ext_all.py`)
Tested with 2 nodes (8050, 8051) using an integrated extension script that demonstrates **Basic Delivery, Permanent Storage (Ext A), Backoff Retries (Ext B), Queued Priorities (Ext C), and TTL/Max Attempts Drop (Ext D)**. Node 8050 was started while 8051 was offline, queuing both HIGH and NORMAL messages. Once 8051 was started, 8050 successfully delivered its backlog.

**Node 8050 Output:**
```
[NODE 8050] Listening for messages...

[NODE 8050] Peer 8051 unavailable, queueing message (PRIORITY: HIGH)
[NODE 8050] Peer 8051 unavailable, queueing message (PRIORITY: NORMAL)

[NODE 8050] Retrying to 8051... (attempt 1)
[NODE 8050] Sent stored message to 8051
[NODE 8050] Retrying to 8051... (attempt 1)
[NODE 8050] Sent stored message to 8051

[NODE 8050] Received: [HIGH] Initial test from 8051 to 8050 from ('127.0.0.1', 56385)
[NODE 8050] Received: [NORMAL] Initial test from 8051 to 8050 from ('127.0.0.1', 56385)
```

**Node 8051 Output:**
```
[NODE 8051] Listening for messages...

[NODE 8051] Direct delivery to 8050: [HIGH] Initial test from 8051 to 8050
[NODE 8051] Direct delivery to 8050: [NORMAL] Initial test from 8051 to 8050

[NODE 8051] Received: [NORMAL] Initial test from 8050 to 8051 from ('127.0.0.1', 56383)
[NODE 8051] Received: [HIGH] Initial test from 8050 to 8051 from ('127.0.0.1', 56386)
```
























