import subprocess
import platform
import socket
import time
import csv
import os
from datetime import datetime

# Devices to monitor
devices = [
    {
        "ip": "127.0.0.1",
        "ports": [8000, 8001]
    }
]


def check_device(ip):
    system = platform.system().lower()

    if system == "windows":
        command = ["ping", "-n", "1", "-w", "1000", ip]
    else:
        command = ["ping", "-c", "1", "-W", "1", ip]

    try:
        result = subprocess.run(
            command,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=3
        )

        return result.returncode == 0

    except (subprocess.TimeoutExpired, OSError):
        return False

def check_port(ip, port):
    try:
        if not 1 <= int(port) <= 65535:
            return "ERROR"

        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(2)
            result = sock.connect_ex((ip, int(port)))

            if result == 0:
                return "OPEN"

            return "CLOSED / UNREACHABLE"

    except (socket.error, ValueError, TypeError):
        return "ERROR"
def save_to_csv(results):

    log_file = "logs/monitoring.csv"

    # Create logs folder if it doesn't exist
    os.makedirs("logs", exist_ok=True)

    file_exists = os.path.exists(log_file)

    with open(log_file, "a", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        # Write headings only for a new/empty file
        if not file_exists or os.path.getsize(log_file) == 0:
            writer.writerow([
                "Timestamp",
                "IP Address",
                "Device Status",
                "Port",
                "Port Status"
            ])

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        for device in results:

            if device["ports"]:
                for port in device["ports"]:
                    writer.writerow([
                        timestamp,
                        device["ip"],
                        device["status"],
                        port["port"],
                        port["status"]
                    ])

            else:
                writer.writerow([
                    timestamp,
                    device["ip"],
                    device["status"],
                    "",
                    ""
                ])
# Collect monitoring data for Flask
def get_monitoring_data():
    results = []

    for device in devices:
        ip = device["ip"]
        is_up = check_device(ip)

        device_data = {
            "ip": ip,
            "status": "UP" if is_up else "DOWN",
            "ports": []
        }

        if is_up:
            for port in device["ports"]:
                port_status = check_port(ip, port)

                device_data["ports"].append({
                    "port": port,
                    "status": port_status
                })

        results.append(device_data)
    save_to_csv(results)
    return results


# Run continuous monitoring only when this file is executed directly
if __name__ == "__main__":
    try:
        while True:
            print("\nMonitoring started...")

            for device in get_monitoring_data():
                print("\nDevice IP:", device["ip"])
                print("Device Status:", device["status"])

                for port in device["ports"]:
                    print("Port:", port["port"])
                    print("Port Status:", port["status"])

            print("\nNext check in 10 seconds...")
            time.sleep(10)

    except KeyboardInterrupt:
        print("\nMonitoring stopped.")