# CodeAlpha_NetworkSniffer
## Basic Network Sniffer
CodeAlpha Cyber Security Internship - Task 1

## Overview
A Python network packet sniffer built using Scapy
that captures live network traffic and displays
detailed packet information in real time.

## What It Captures
- Source and Destination IP addresses
- Protocol (TCP / UDP / ICMP)
- Source and Destination Port numbers
- Payload preview of each packet

## Requirements
pip install scapy

## How to Run
sudo python3 sniffer.py

## Sample Output
[20:24:20] ICMP 192.168.1.8 -> 8.8.8.8
[20:29:43] UDP 192.168.1.8:36533 -> 192.168.1.1:53
[20:23:40] UDP 192.168.1.6:63138 -> 224.0.0.252:5355

## What I Learned
- How network packets are structured
- Difference between TCP UDP and ICMP protocols
- How port numbers identify services
- How DNS queries work
- How devices communicate on a local network
- Why HTTPS encryption is important
- Legal and ethical aspects of packet capture

## Tools Used
- Python 3
- Scapy library
- Kali Linux

## Legal Notice
This tool is for educational purposes only.
Only use on networks you own or have permission to monitor.
