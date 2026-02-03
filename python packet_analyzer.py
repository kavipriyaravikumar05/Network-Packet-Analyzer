# Ethical Network Packet Analyzer (Simulation)
# Educational purpose only
packets = [
    {"src": "192.168.1.2", "dst": "142.250.190.14", "protocol": "TCP", "data": "GET /index.html"},
    {"src": "192.168.1.2", "dst": "8.8.8.8", "protocol": "UDP", "data": "DNS Query"},
    {"src": "192.168.1.5", "dst": "192.168.1.1", "protocol": "ICMP", "data": "Ping Request"}
]
print("Network Packet Analyzer\n")
for i, packet in enumerate(packets, start=1):
    print(f"Packet {i}")
    print(f" Source IP      : {packet['src']}")
    print(f" Destination IP : {packet['dst']}")
    print(f" Protocol       : {packet['protocol']}")
    print(f" Payload        : {packet['data']}")
    print("-" * 40)