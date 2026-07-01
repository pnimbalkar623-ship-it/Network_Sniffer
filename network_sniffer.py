from scapy.all import *
from datetime import datetime

# Counter for packets
packet_count = 0

# Open log file
log_file = open("packet_log.txt", "a")

# Function to process captured packets
def packet_callback(packet):
    global packet_count
    packet_count += 1

    print("\n" + "=" * 70)
    print(f"📦 Packet Number      : {packet_count}")
    print(f"⏰ Time               : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    # Check if packet contains IP layer
    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst

        print(f"🌐 Source IP          : {src_ip}")
        print(f"🌐 Destination IP     : {dst_ip}")

        # Check protocol
        if TCP in packet:
            protocol = "TCP"
            src_port = packet[TCP].sport
            dst_port = packet[TCP].dport

        elif UDP in packet:
            protocol = "UDP"
            src_port = packet[UDP].sport
            dst_port = packet[UDP].dport

        elif ICMP in packet:
            protocol = "ICMP"
            src_port = "-"
            dst_port = "-"

        else:
            protocol = "OTHER"
            src_port = "-"
            dst_port = "-"

        print(f"📡 Protocol           : {protocol}")
        print(f"🔌 Source Port        : {src_port}")
        print(f"🔌 Destination Port   : {dst_port}")

        # Save details to file
        log_file.write(
            f"{packet_count}, "
            f"{datetime.now()}, "
            f"{src_ip}, "
            f"{dst_ip}, "
            f"{protocol}, "
            f"{src_port}, "
            f"{dst_port}, "
            f"{len(packet)} bytes\n"
        )

    else:
        print("⚠ Non-IP Packet Captured")

    print(f"📏 Packet Size        : {len(packet)} bytes")
    print("=" * 70)


print("🚀 Advanced Network Sniffer Started")
print("📌 Capturing 100 packets...")
print("📌 Browse websites or use the internet to generate traffic.\n")

# Start sniffing
sniff(prn=packet_callback, store=False, count=100)

# Close log file
log_file.close()

print("\n✅ Sniffing Completed Successfully!")
print(f"📊 Total Packets Captured: {packet_count}")
print("📝 Packet details saved in 'packet_log.txt'")
