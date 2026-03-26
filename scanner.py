import socket
from datetime import datetime

COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    139: "NetBIOS",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    8080: "HTTP Proxy"
}


def scan_port(target, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)

    try:
        result = s.connect_ex((target, port))
        if result == 0:
            service = COMMON_PORTS.get(port, "Unknown")
            return f"[+] Port {port} OPEN ({service})"
    except:
        pass
    finally:
        s.close()

    return None


def start_scan(target):
    print(f"\nScanning target: {target}")
    print("Starting scan...\n")

    start_time = datetime.now()

    open_ports = []

    for port in range(1, 1025):
        result = scan_port(target, port)
        if result:
            print(result)
            open_ports.append(result)

    end_time = datetime.now()
    duration = end_time - start_time

    print("\nScan finished.")
    print(f"Time taken: {duration}")

    return open_ports