from scapy.all import sniff, IP

def packet_callback(packet):
    if packet.haslayer(IP):
        print("----- packet captured -----")
        print("source IP:", packet[IP].src)
        print("Destination IP:", packet[IP].dst)
        print("protocol:", packet[IP].proto)
        print("payload:", bytes(packet.payload))
        print("\n")
        
sniff(prn=packet_callback, count=10)        