import socket
import sys

# When calling the program, you need to provide an IP to send the message to.
# The IPs in the topology are: h1: 10.0.0.2, h2: 10.0.0.3, attacker: 10.0.0.1

target_IP = "10.0.0.3"  # IP-address for the receiver of the message (here set as h2)
port = 9999 		# The port to send the message to on the receiver
message = "Makima is listening"

# send the message:
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((target_IP, port))
s.send(message.encode())
s.close
