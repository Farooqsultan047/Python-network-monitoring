import json
import psutil
from datetime import datetime

# ==========================================
# NETWORK STATS
# ==========================================
def get_network_stats():

    try:

        net = psutil.net_io_counters()

        data = {

            "bytes_sent": net.bytes_sent,

            "bytes_recv": net.bytes_recv,

            "packets_sent": net.packets_sent,

            "packets_recv": net.packets_recv,

            "timestamp": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        }

        return data

    except Exception as e:

        return {
            "error": str(e)
        }


# ==========================================
# ACTIVE CONNECTIONS
# ==========================================
def active_connections(limit=20):

    result = []

    try:

        connections =
        psutil.net_connections(kind="inet")

        seen = set()

        for conn in connections:

            try:

                # ONLY REMOTE ACTIVE CONNECTIONS
                if not conn.raddr:
                    continue

                local_ip =
                conn.laddr.ip \
                if conn.laddr else "N/A"

                local_port =
                conn.laddr.port \
                if conn.laddr else "N/A"

                remote_ip =
                conn.raddr.ip \
                if conn.raddr else "N/A"

                remote_port =
                conn.raddr.port \
                if conn.raddr else "N/A"

                connection_key = (
                    local_ip,
                    remote_ip,
                    remote_port
                )

                # REMOVE DUPLICATES
                if connection_key in seen:
                    continue

                seen.add(connection_key)

                result.append({

                    "local":
                    f"{local_ip}:{local_port}",

                    "remote":
                    f"{remote_ip}:{remote_port}",

                    "status":
                    conn.status,

                    "pid":
                    conn.pid,

                    "family":
                    str(conn.family),

                    "type":
                    str(conn.type)
                })

                # LIMIT RESULTS
                if len(result) >= limit:
                    break

            except:
                continue

        return result

    except Exception as e:

        return [{
            "error": str(e)
        }]


# ==========================================
# MAIN
# ==========================================
if __name__ == "__main__":

    try:

        output = {

            "network_stats":
            get_network_stats(),

            "active_connections":
            active_connections()
        }

        print(
            json.dumps(
                output,
                indent=2
            ),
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