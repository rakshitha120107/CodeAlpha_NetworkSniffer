from scapy.all import sniff, IP, TCP, UDP, ICMP, Raw
import datetime

def handle_packet(pkt):
    if not pkt.haslayer(IP):
        return

    ip = pkt[IP]
    src = ip.src
    dst = ip.dst
    timestamp = datetime.datetime.now().strftime("%H:%M:%S")

    if pkt.haslayer(TCP):
        proto = "TCP"
        sport = pkt[TCP].sport
        dport = pkt[TCP].dport
    elif pkt.haslayer(UDP):
        proto = "UDP"
        sport = pkt[UDP].sport
        dport = pkt[UDP].dport
    elif pkt.haslayer(ICMP):
        proto = "ICMP"
        sport = None
        dport = None
    else:
        proto = "OTHER"
        sport = None
        dport = None

    if sport and dport:
        print(f"[{timestamp}] {proto} {src}:{sport} -> {dst}:{dport}")
    else:
        print(f"[{timestamp}] {proto} {src} -> {dst}")

    if pkt.haslayer(Raw):
        payload = bytes(pkt[Raw].load)
        preview = "".join(chr(b) if 32 <= b < 127 else "." for b in payload[:50])
        print(f"          payload: {preview}")

print("Starting Network Sniffer...")
print("Press Ctrl+C to stop\n")

sniff(prn=handle_packet, store=False)
