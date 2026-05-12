import datetime
import json
import os

LOG_FILE = "log.txt"


def log_data(data, log_type="INFO"):
    """
    Enhanced logger for network monitoring system
    Supports timestamp + structured logs
    """

    time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # If data is dict, convert to JSON
    if isinstance(data, dict):
        data = json.dumps(data)

    log_entry = f"[{time}] [{log_type}] {data}"

    with open(LOG_FILE, "a") as file:
        file.write(log_entry + "\n")

    return log_entry


def log_connection(ip, status="CONNECTED"):
    """Special function for network events"""
    time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{time}] [CONNECTION] IP: {ip} | STATUS: {status}"

    with open(LOG_FILE, "a") as file:
        file.write(entry + "\n")

    return entry


def log_alert(message):
    """Dedicated alert logging"""
    time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{time}] [ALERT] {message}"

    with open(LOG_FILE, "a") as file:
        file.write(entry + "\n")

    return entry