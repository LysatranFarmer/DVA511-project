# Script that opens a port up to listen for traffic
import socket

port = 9999

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# Open up all interfaces to listen on port 9999:
s.bind(("", port))
s.listen(1)

# keep the port open until the CLI closes it:
try:
	while True:
		# Accept incoming message:
		conn, source_addr = s.accept()
		print(f"Received connection from {source_addr}")
		data = conn.recv(1024)
		print(f"Received message: {data.decode()}")
# except CTRL+c in CLI:
except KeyboardInterrupt:
	s.close()
