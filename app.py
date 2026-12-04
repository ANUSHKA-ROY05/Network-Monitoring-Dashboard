from flask import Flask, render_template
from monitor import get_monitoring_data
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():
    devices = get_monitoring_data()

    total_devices = len(devices)

    online_devices = sum(
        1 for device in devices
        if device["status"] == "UP"
    )

    offline_devices = total_devices - online_devices

    last_checked = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    return render_template(
        "index.html",
        devices=devices,
        total_devices=total_devices,
        online_devices=online_devices,
        offline_devices=offline_devices,
        last_checked=last_checked
    )
if __name__ == "__main__":
    app.run(debug=True)

    # python -m http.server 8000 --bind 127.0.0.1