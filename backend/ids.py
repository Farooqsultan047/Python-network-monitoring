import psutil
import json
import socket

# ==========================
# CONNECTION ANALYZER
# ==========================
def get_connections():

    try:

        conns = psutil.net_connections(kind="inet")

        tcp = 0
        udp = 0

        connection_list = []

        for c in conns:

            try:

                # TCP / UDP COUNT
                if c.type == socket.SOCK_STREAM:
                    tcp += 1

                elif c.type == socket.SOCK_DGRAM:
                    udp += 1

                # ACTIVE CONNECTIONS ONLY
                if c.raddr:

                    connection_list.append({

                        "local":
                        f"{c.laddr.ip}:{c.laddr.port}"
                        if c.laddr else "N/A",

                        "remote":
                        f"{c.raddr.ip}:{c.raddr.port}"
                        if c.raddr else "N/A",

                        "status":
                        c.status,

                        "pid":
                        c.pid if c.pid else "N/A"
                    })

            except:
                pass

        return {

            "success": True,

            "tcp_connections": tcp,

            "udp_connections": udp,

            "total_connections": len(conns),

            "active_connections": connection_list
        }

    except Exception as e:

        return {

            "success": False,

            "error": str(e)
        }


# ==========================
# MAIN
# ==========================
if __name__ == "__main__":

    print(
        json.dumps(get_connections()),
        end=""
    )