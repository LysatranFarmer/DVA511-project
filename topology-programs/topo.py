# Create two hosts, h1 and h2 with specified ip-addresses.
from mininet.net import Mininet
from mininet.node import Controller
from mininet.cli import CLI
from mininet.log import setLogLevel

setLogLevel("info")

# Not sure if this is necessary, I saw it in a guide
net = Mininet(controller=Controller)
net.addController("c0") # Network controller

# Create hosts:
attacker = net.addHost("attacker", ip = "10.0.0.1/24", mac="e2:cd:d7:26:d9:10")
h1 = net.addHost("h1", ip = "10.0.0.2/24", mac="96:b7:ff:09:ad:8b") # this is the one bad things will be done to
h2 = net.addHost("h2", ip = "10.0.0.3/24", mac="1e:6e:91:bd:29:c6") # h1's friend


switch = net.addSwitch("s1") # Network switch

# Add connections between hosts and the switch:
net.addLink(attacker, switch)
net.addLink(h1, switch)
net.addLink(h2, switch)

net.start()

attacker.cmd("sysctl -w net.ipv4.ip_forward=1") # necessary to make IP forwarding possible, otherwise ARP spoofing breaks.
attacker.cmd("source ../python-venv/bin/activate")
# Further proofing, because I saw people recommend it online:
attacker.cmd("sysctl -w net.ipv4.conf.all.rp_filter=0")

CLI(net)
net.stop()

