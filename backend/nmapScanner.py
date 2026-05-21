import json
import subprocess
import re

# =========================
# NETWORK SCANNER USING NMAP
# =========================
def scan_network(ip_range="10.143.11.0/24"):

    try:
        # run nmap
        result = subprocess.run(
            ["nmap", "-sn", ip_range],
            capture_output=True,
            text=True
        )

        output = result.stdout

        devices = []

        current_ip = None
        current_mac = None

        # parse nmap output
        for line in output.split("\n"):

            # IP detect
            ip_match = re.search(r"Nmap scan report for (.+)", line)
            if ip_match:
                current_ip = ip_match.group(1)
                current_mac = None

            # MAC detect
            mac_match = re.search(r"MAC Address: ([0-9A-Fa-f:]+)", line)
            if mac_match:
                current_mac = mac_match.group(1)

            # finalize block
            if line.strip() == "" and current_ip:

                devices.append({
                    "ip": current_ip,
                    "mac": current_mac if current_mac else "Unknown",
                    "status": "Online"
                })

                current_ip = None
                current_mac = None

        # last push safety
        if current_ip:
            devices.append({
                "ip": current_ip,
                "mac": current_mac if current_mac else "Unknown",
                "status": "Online"
            })

        return devices

    except Exception as e:
        return [{"error": str(e)}]


# =========================
# MAIN
# =========================
if __name__ == "__main__":
    data = scan_network()
    print(json.dumps(data))