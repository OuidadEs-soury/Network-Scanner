from banner import show_banner
from scanner import start_scan
import socket


def resolve_target(target):
    try:
        return socket.gethostbyname(target)
    except socket.gaierror:
        print("Could not resolve host.")
        return None


def main():
    show_banner()

    target = input("Enter target IP or domain: ").strip()

    resolved_ip = resolve_target(target)

    if not resolved_ip:
        return

    print(f"Resolved IP: {resolved_ip}")

    results = start_scan(resolved_ip)

    if results:
        with open("scan_results.txt", "w") as file:
            for line in results:
                file.write(line + "\n")

        print("\nResults saved to scan_results.txt")
    else:
        print("\nNo open ports found.")


if __name__ == "__main__":
    main()