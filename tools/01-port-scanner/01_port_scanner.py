#!/usr/bin/env python3
"""
TOOL 01 — PORT SCANNER
Knocks on the doors (ports) of ONE machine and reports which ones answer.

LAB RULE: Only scan machines you OWN or have written permission to test.
Start with 127.0.0.1 (your own computer) and your own lab VMs.

HOW TO USE: fill in the CONFIG block below, then run:  python3 01_port_scanner.py
"""
import socket
from datetime import datetime

# ================= CONFIG — FILL IN YOUR INFO =================
TARGET = "127.0.0.1"        # IP or hostname YOU OWN. "127.0.0.1" = this computer.
PORTS = "22,80,443,3306,8080"   # comma list, or a range like "1-1024"
TIMEOUT = 1.0               # seconds to wait for each door to answer
SAVE_TO = "scan_results.txt"    # results file ("" = don't save)
# ===============================================================

# Common port names so the output reads like English, not numbers.
WELL_KNOWN = {21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP", 53: "DNS",
              80: "HTTP", 110: "POP3", 143: "IMAP", 443: "HTTPS",
              3306: "MySQL", 3389: "RDP", 5432: "PostgreSQL", 8080: "HTTP-alt"}


def parse_ports(spec):
    """Turn '22,80' or '1-1024' into a clean list of port numbers."""
    ports = []
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            start, end = part.split("-", 1)
            ports.extend(range(int(start), int(end) + 1))
        elif part:
            ports.append(int(part))
    return sorted(set(ports))


def scan_one(target, port, timeout):
    """Try one door. Returns True if something answered (port is open)."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        result = sock.connect_ex((target, port))  # 0 = connected!
        return result == 0
    except socket.gaierror:
        raise SystemExit(f"[!] Cannot resolve '{target}'. Check the address.")
    finally:
        sock.close()


def main():
    print("=" * 58)
    print(" PORT SCANNER — your machine, your rules")
    print("=" * 58)
    started = datetime.now()
    print(f" Target : {TARGET}")
    print(f" Started: {started:%Y-%m-%d %H:%M:%S}")
    print("-" * 58)

    ports = parse_ports(PORTS)
    open_ports = []
    for port in ports:
        if scan_one(TARGET, port, TIMEOUT):
            name = WELL_KNOWN.get(port, "unknown")
            print(f" [+] Port {port:<6} OPEN   ({name})")
            open_ports.append(port)

    print("-" * 58)
    print(f" Done. {len(open_ports)} open out of {len(ports)} checked.")
    if SAVE_TO:
        with open(SAVE_TO, "a") as fh:
            fh.write(f"{started:%Y-%m-%d %H:%M:%S} {TARGET} open: {open_ports}\n")
        print(f" Results saved to {SAVE_TO}")


if __name__ == "__main__":
    main()
