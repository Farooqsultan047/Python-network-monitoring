from flask import Flask, jsonify, render_template
from monitor import get_network_stats, active_connections
from sniffer import start_sniffing
from alert import check_alert
from ids import get_alerts
app = Flask(__name__)
from scanner import scan_network
# -------------------------
# DASHBOARD PAGE
# -------------------------
from flask import Flask, jsonify, render_template
from ids import get_alerts

app = Flask(__name__)

@app.route("/")
def dashboard():
    return render_template("dashboard.html")
# scanner
@app.route("/devices")
def devices():
    return jsonify(scan_network())

@app.route("/ids-alerts")
def ids_alerts():
    return jsonify(get_alerts())

# -------------------------
# NETWORK STATS API
# -------------------------
@app.route("/stats")
def stats():
    data = get_network_stats()
    return jsonify(data)


# -------------------------
# ACTIVE CONNECTIONS
# -------------------------
@app.route("/connections")
def connections():
    data = active_connections()
    return jsonify(data)


# -------------------------
# ALERT CHECK API
# -------------------------
@app.route("/alert/<int:bytes_sent>")
def alert(bytes_sent):
    result = check_alert(bytes_sent)
    return jsonify(result)


# -------------------------
# START SERVER
# -------------------------
if __name__ == "__main__":
    print(" Network Monitor Dashboard Running...")
    app.run(debug=True)