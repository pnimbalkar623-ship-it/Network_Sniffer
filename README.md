# CodeAlpha Advanced Network Sniffer

## 📌 Overview
This project is developed as part of the CodeAlpha Cyber Security Internship.

The Advanced Network Sniffer is built using Python and Scapy. It captures live network packets and displays important information such as source and destination IP addresses, protocol type, ports, timestamps, and packet size. It also stores captured packet information in a log file for later analysis.

## 🚀 Features

- Live packet capturing
- Source IP Address
- Destination IP Address
- Protocol Detection (TCP, UDP, ICMP)
- Source & Destination Ports
- Timestamp for every packet
- Packet Size
- Automatic logging to a text file
- Captures a specified number of packets

## 🛠 Technologies Used

- Python 3
- Scapy
- Npcap (Windows)

## 📂 Project Files

```
network_sniffer.py
packet_log.txt
README.md
```

## ▶️ How to Run

1. Install Python.
2. Install Scapy:
   ```
   pip install scapy
   ```
3. Install Npcap.
4. Run:
   ```
   python network_sniffer.py
   ```

## 📸 Sample Output

```
Packet Number : 1
Source IP : 192.168.1.5
Destination IP : 142.250.xxx.xxx
Protocol : TCP
Source Port : 53210
Destination Port : 443
Packet Size : 74 bytes
```

## 📖 Learning Outcomes

- Network Packet Analysis
- TCP/IP Fundamentals
- Packet Sniffing
- Scapy Library
- Cyber Security Basics

## 👩‍💻 Author

**Pooja Nimbalkar**

CodeAlpha Cyber Security Intern
