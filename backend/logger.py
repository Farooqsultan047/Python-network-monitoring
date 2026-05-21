import json
import os

LOG_FILE = "alerts.log"

def log_alert(message):
    with open(LOG_FILE, "a") as f:
        f.write(message + "\n")


def check_alerts(device_count):
    if device_count > 5:
        log_alert(f"High device count detected: {device_count}")
        return "ALERT: Too many devices connected!"

    return "OK"


if __name__ == "__main__":
    print(check_alerts(6))