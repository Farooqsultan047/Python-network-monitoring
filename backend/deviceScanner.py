import json
import socket
import logging
from scapy.all import ARP, Ether, srp

# ==========================================
# HIDE SCAPY WARNINGS
# ==========================================
logging.getLogger("scapy.runtime").setLevel(logging.ERROR)

# ==========================================
# NETWORK SCANNER
# ==========================================
def scan_network(ip_range="192.168.1.0/24"):

    devices = []

    try:

        # ARP REQUEST
        arp = ARP(pdst=ip_range)

        # BROADCAST PACKET
        ether = Ether(dst="ff:ff:ff:ff:ff:ff")

        # FINAL PACKET
        packet = ether / arp

        # SEND PACKETS
        result = srp(
            packet,
            timeout=3,
            retry=2,
            verbose=0
        )[0]

        # REMOVE DUPLICATES
        seen_ips = set()

        for _, received in result:

            ip = str(received.psrc).strip()
            mac = str(received.hwsrc).strip()

            # SKIP DUPLICATES
            if ip in seen_ips:
                continue

            seen_ips.add(ip)

            # HOSTNAME LOOKUP
            try:
                hostname = socket.gethostbyaddr(ip)[0]
            except:
                hostname = "Unknown"

            # DEVICE OBJECT
            device = {
                "ip": ip,
                "mac": mac,
                "hostname": hostname,
                "status": "Online"
            }

            devices.append(device)

        # SORT DEVICES
        devices.sort(
            key=lambda x: list(
                map(int, x["ip"].split("."))
            )
        )

        return devices

    except Exception as e:

        return [{
            "error": str(e)
        }]


# ==========================================
# MAIN
# ==========================================
if __name__ == "__main__":

    try:

        scanned_devices = scan_network()

        print(
            json.dumps(scanned_devices),
            end=""
        )

    except Exception as e:

        print(
            json.dumps({
                "success": False,
                "error": str(e)
            }),
            end=""
        )