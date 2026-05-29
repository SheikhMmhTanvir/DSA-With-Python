from scapy.all import *

target_ip = "192.168.0.1"   # your router IP

packet = IP(dst=target_ip)/ICMP()
response = sr1(packet, timeout=2)

if response:
    print("Received reply!")
    response.show()
else:
    print("No reply")


# from scapy.all import *

# def packet_callback(packet):
#     print(packet.summary())

# sniff(prn=packet_callback, count=50)  # capture 5 packets