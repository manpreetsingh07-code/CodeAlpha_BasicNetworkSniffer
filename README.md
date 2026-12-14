# CodeAlpha – Basic Network Sniffer

## About the Project
This project is a Basic Network Sniffer developed using Python and Scapy as part of the CodeAlpha Cyber Security Internship.

It captures authorized network traffic and displays basic packet information.

## Features
- Captures network packets
- Displays Source IP Address
- Displays Destination IP Address
- Identifies network protocols (TCP, UDP, ICMP)
- Displays packet size
- Shows source and destination ports
- Displays packet timestamp

## Technologies Used
- Python
- Scapy
- Npcap
- Visual Studio Code

## Installation

Install Scapy:

```bash
python -m pip install scapy
```

Install Npcap on Windows before using live packet capture.

## How to Run

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run:

```bash
python sniffer.py
```

4. Press `CTRL + C` to stop packet capture.

## Project Purpose
The purpose of this project is to understand basic network packet capture and analyze network traffic metadata.

## Disclaimer
This tool is intended only for educational purposes and authorized network monitoring. Do not capture traffic without permission.