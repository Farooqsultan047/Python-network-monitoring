from scapy.all import ARP, Ether, srp

def scan_network(ip_range="192.168.199.1/24"):

    devices = []

    # ARP request
    arp = ARP(pdst=ip_range)

    # Broadcast
    ether = Ether(dst="ff:ff:ff:ff:ff:ff")

    packet = ether / arp

    result = srp(packet, timeout=2, verbose=0)[0]

    for sent, received in result:

        devices.append({
            "ip": received.psrc,
            "mac": received.hwsrc
        })

    return devices