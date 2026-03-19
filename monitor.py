import psutil

def get_network_stats():
    net = psutil.net_io_counters()
    print("Bytes Sent:", net.bytes_sent)
    print("Bytes Received:", net.bytes_recv)

def active_connections():
    connections = psutil.net_connections()
    print("\nActive Connections:")
    for conn in connections[:5]:
        if conn.raddr:
            print(f"{conn.laddr} -> {conn.raddr} | {conn.status}")  