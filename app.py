from flask import Flask, render_template
from monitor import get_monitoring_data
from datetime import datetime
import csv
import os

app = Flask(__name__)



def get_monitoring_history():

    log_file = "logs/monitoring.csv"

    print("CSV Path:", os.path.abspath(log_file))
    print("CSV Exists:", os.path.exists(log_file))

    if not os.path.exists(log_file):
        return []

    with open(log_file, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)
        history = list(reader)

    print("Records Found:", len(history))

    return history[-10:][::-1]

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

    history = get_monitoring_history()
    print("History sent to HTML:", len(history))
    print("First history record:", history[0] if history else "Empty")

    return render_template(
        "index.html",
        devices=devices,
        total_devices=total_devices,
        online_devices=online_devices,
        offline_devices=offline_devices,
        last_checked=last_checked,
        history=history
    )
if __name__ == "__main__":
    app.run(debug=True)

    # python -m http.server 8000 --bind 127.0.0.1