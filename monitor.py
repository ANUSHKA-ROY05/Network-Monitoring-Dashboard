
import subprocess
import platform
import socket

def check_device(ip):

    system = platform.system().lower()  #identifies whether the model is of windows or linux...

    if system == "windows":
        command = ["ping", "-n", "1", "-w", "1000", ip]
    else:
        command = ["ping", "-c", "1", "-W", "1", ip]

    result = subprocess.run(
        command,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    ) #this will run the ping command hide the extra code and return values like 0 or 1

    if result.returncode == 0:  #to check for successful ping
        return "UP"
    else:
        return "DOWN"




devices = [
    "8.8.8.8",        # Reachable (Google Public DNS)
    "192.0.2.1",      # Unreachable (TEST-NET-1 documentation range)
    "1.1.1.1",        # Reachable (Cloudflare DNS)
    "240.0.0.1",      # Unreachable (Reserved for future use / Class E)
    "208.67.222.222", # Reachable (OpenDNS)
    "198.51.100.42",  # Unreachable (TEST-NET-2 documentation range)
    "9.9.9.9",        # Reachable (Quad9 DNS)
    "203.0.113.99"    # Unreachable (TEST-NET-3 documentation range)
]

for ip in devices:
    status = check_device(ip)

    print("--------------------")
    print("Device IP:", ip)
    print("Device Status:", status)

