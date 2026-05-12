from collections import defaultdict
import time

# store alerts
alerts = []

# store packet counts
ip_traffic = defaultdict(int)

# time tracking
start_time = time.time()

# threshold
PACKET_LIMIT = 20


def detect_intrusion(src_ip):
    """
    Detect suspicious traffic from same IP
    """

    global start_time

    ip_traffic[src_ip] += 1

    elapsed = time.time() - start_time

    # reset every 10 sec
    if elapsed > 10:
        ip_traffic.clear()
        start_time = time.time()

    # intrusion detection
    if ip_traffic[src_ip] > PACKET_LIMIT:

        alert = f"🚨 Possible DoS Attack Detected from {src_ip}"

        print(alert)

        # save alert
        alerts.append(alert)

        return {
            "status": "attack",
            "message": alert,
            "ip": src_ip
        }

    return {
        "status": "normal"
    }


def get_alerts():
    return alerts