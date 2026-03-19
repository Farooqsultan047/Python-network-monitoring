# sniffer.py
from scapy.all import sniff

def packet_callback(packet):
    print(packet.summary())

def start_sniffing():
    print("📡 Sniffing started...\n")
    sniff(prn=packet_callback, count=10)