from scapy.all import sniff, IP
from logger import log_data
from alert import check_alert
from ids import detect_intrusion

captured_packets = []


def packet_callback(packet):

    if packet.haslayer(IP):

        data = {
            "src_ip": packet[IP].src,
            "dst_ip": packet[IP].dst,
            "protocol": packet.proto,
            "size": len(packet)
        }

        captured_packets.append(data)

        # logging
        log_data(data, log_type="PACKET")

        # alerts
        check_alert(data["size"], device_ip=data["src_ip"])

        # 🚨 IDS detection
        detect_intrusion(packet[IP].src)


def start_sniffing(packet_limit=20):

    print("📡 Sniffing Started...\n")

    sniff(
        prn=packet_callback,
        store=False,
        count=packet_limit
    )


def get_captured_packets():
    return captured_packets