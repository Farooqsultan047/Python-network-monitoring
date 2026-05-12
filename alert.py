import datetime
import os

LOG_FILE = "alerts.log"

# configurable threshold (MB)
ALERT_THRESHOLD = 1  # 1MB


def log_alert(message):
    """Save alert to file with timestamp"""
    time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a") as f:
        f.write(f"[{time}] {message}\n")


def check_alert(bytes_sent, device_ip="Unknown"):
    """Check network usage and trigger alerts"""

    mb_used = bytes_sent / (1024 * 1024)

    if mb_used > ALERT_THRESHOLD:
        alert_msg = f"⚠️ HIGH USAGE DETECTED | IP: {device_ip} | Usage: {mb_used:.2f} MB"

        print(alert_msg)

        # Save to log file
        log_alert(alert_msg)

        return {
            "status": "alert",
            "ip": device_ip,
            "usage_mb": mb_used
        }

    return {
        "status": "normal",
        "ip": device_ip,
        "usage_mb": mb_used
    }