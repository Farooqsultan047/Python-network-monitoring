# alert.py
def check_alert(bytes_sent):
    if bytes_sent > 1000000:  # 1MB
        print("⚠️ High Data Usage Alert!")