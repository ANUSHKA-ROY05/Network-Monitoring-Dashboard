import subprocess
import platform
import socket
import time


# STEP 1: Check device availability
def check_device(ip):

    system = platform.system().lower()  #identifies whether the model is of windows or linux...

    if system == "windows":
        command = ["ping", "-n", "1", "-w", "1000", ip]
    else:
        command = ["ping", "-c", "1", "-W", "1", ip]

    result = subprocess.run(        #this will run the ping command hide the extra code and return values like 0 or 1

        command,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    return result.returncode == 0       #to check for successful ping


# STEP 2: Check port availability
def check_port(ip, port):

    try:
        with socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        ) as sock:

            sock.settimeout(2)
            result = sock.connect_ex((ip, port))

            if result == 0:
                return "OPEN"

            return "CLOSED / UNREACHABLE"

    except socket.error:
        return "ERROR"


# STEP 3: Monitor devices
devices = [
    {
        "ip": "127.0.0.1",
        "ports": [8000, 8001]
    }
]

while True:
    print("\nMonitoring started...")
    for device in devices:

        ip = device["ip"]

        print("\n========================")
        print("Device IP:", ip)

        device_status = check_device(ip)

        if device_status:

            print("Device Status: UP")

            for port in device["ports"]:

                port_status = check_port(ip, port)

                print("Port:", port)
                print("Port Status:", port_status)

        else:
            print("Device Status: DOWN")
            print("Port checking skipped")
    print("\nNext check in 10 seconds...")
    time.sleep(10)

    
# devices = [
#     "8.8.8.8",        # Reachable (Google Public DNS)
#     "192.0.2.1",      # Unreachable (TEST-NET-1 documentation range)
#     "1.1.1.1",        # Reachable (Cloudflare DNS)
#     "240.0.0.1",      # Unreachable (Reserved for future use / Class E)
#     "208.67.222.222", # Reachable (OpenDNS)
#     "198.51.100.42",  # Unreachable (TEST-NET-2 documentation range)
#     "9.9.9.9",        # Reachable (Quad9 DNS)
#     "203.0.113.99"    # Unreachable (TEST-NET-3 documentation range)
# ]

