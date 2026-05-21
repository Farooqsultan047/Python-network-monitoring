import psutil
import json
import socket

# ==========================
# ACTIVE CONNECTIONS
# ==========================
def get_connections():

    connections_data = []

    try:

        # GET ALL INTERNET CONNECTIONS
        connections = psutil.net_connections(kind="inet")

        for conn in connections:

            try:

                # ONLY ACTIVE REMOTE CONNECTIONS
                if conn.raddr:

                    local_ip = (
                        f"{conn.laddr.ip}:{conn.laddr.port}"
                        if conn.laddr else "N/A"
                    )

                    remote_ip = (
                        f"{conn.raddr.ip}:{conn.raddr.port}"
                        if conn.raddr else "N/A"
                    )

                    pid = conn.pid if conn.pid else "N/A"

                    # PROCESS NAME
                    process_name = "Unknown"

                    try:
                        process_name = psutil.Process(
                            conn.pid
                        ).name()
                    except:
                        pass

                    connections_data.append({

                        "local": local_ip,

                        "remote": remote_ip,

                        "status": conn.status,

                        "pid": pid,

                        "process": process_name
                    })

            except:
                pass

    except Exception as e:

        return {
            "success": False,
            "error": str(e)
        }

    return {
        "success": True,
        "total_connections": len(connections_data),
        "connections": connections_data
    }


# ==========================
# MAIN
# ==========================
if __name__ == "__main__":

    try:

        data = get_connections()

        print(
            json.dumps(data),
            end=""
        )

    except Exception as e:

        print(json.dumps({

            "success": False,

            "error": str(e)

        }), end="")