
from scapy.all import sniff, IP, TCP, UDP, ICMP
from datetime import datetime

packet_count = 0

def analyze_packet(packet):
    global packet_count

    if IP in packet:
        packet_count += 1

        source_ip = packet[IP].src
        destination_ip = packet[IP].dst

        if TCP in packet:
            protocol = "TCP"
        elif UDP in packet:
            protocol = "UDP"
        elif ICMP in packet:
            protocol = "ICMP"
        else:
            protocol = "Other"

        print("\n========== PACKET DETAILS ==========")

        print("Packet Number:", packet_count)
        print("Time:", datetime.now())
        print("Source IP:", source_ip)
        print("Destination IP:", destination_ip)
        print("Protocol:", protocol)
        print("Packet Size:", len(packet), "bytes")

        if TCP in packet:
            print("Source Port:", packet[TCP].sport)
            print("Destination Port:", packet[TCP].dport)

        elif UDP in packet:
            print("Source Port:", packet[UDP].sport)
            print("Destination Port:", packet[UDP].dport)

        print("====================================")


print("CODEALPHA - BASIC NETWORK SNIFFER")
print("Monitoring authorized network traffic...")
print("Press CTRL + C to stop.")

try:
    sniff(
        filter="ip",
        prn=analyze_packet,
        store=False,
        promisc=False
    )

except KeyboardInterrupt:
    print("\nMonitoring stopped.")
    print("Total Packets Captured:", packet_count)
