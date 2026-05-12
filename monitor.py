import psutil

# -------------------------
# NETWORK STATS (RETURNABLE)
# -------------------------
def get_network_stats():
    net = psutil.net_io_counters()

    data = {
        "bytes_sent": net.bytes_sent,
        "bytes_recv": net.bytes_recv,
        "packets_sent": net.packets_sent,
        "packets_recv": net.packets_recv
    }

    return data


# -------------------------
# ACTIVE CONNECTIONS (STRUCTURED)
# -------------------------
def active_connections(limit=10):
    connections = psutil.net_connections()

    result = []

    for conn in connections:
        if conn.raddr:  # only active remote connections
            result.append({
                "local": f"{conn.laddr.ip}:{conn.laddr.port}" if conn.laddr else None,
                "remote": f"{conn.raddr.ip}:{conn.raddr.port}" if conn.raddr else None,
                "status": conn.status,
                "pid": conn.pid
            })

        if len(result) >= limit:
            break

    return result