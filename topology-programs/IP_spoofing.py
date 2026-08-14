from scapy.all import IP, UDP, send

# Save all MACs from the topology
# This is assuming the attacker knows the MAC addresses of the targets
h1_MAC = "96:b7:ff:09:ad:8b"
h2_MAC = "1e:6e:91:bd:29:c6"
attacker_MAC = "e2:cd:d7:26:d9:10"

# All IPs on the topology:
h1_IP = "10.0.0.2"
h2_IP = "10.0.0.3"
attacker_IP = "10.0.0.1"

# create packet from 'h2' (in reality attacker) to h1)
packet = IP(src=h2_IP, dst=h1_IP) / UDP(dport=9999, sport=80) / b"Hello h1, this is h2. I lost my fangs a long time ago."
send(packet, verbose=False)
