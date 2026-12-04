# 

import subprocess
import platform
import socket
import time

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

    result = subprocess.run(
        command,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    return result.returncode == 0


def check_port(ip, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(2)
            result = sock.connect_ex((ip, port))

            if result == 0:
                return "OPEN"

            return "CLOSED / UNREACHABLE"

    except socket.error:
        return "ERROR"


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