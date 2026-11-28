#!/usr/bin/env python3
"""
TOOL 04 — ARP NETWORK SCANNER
Lists every device on YOUR local network with its IP and MAC address, by
warming up the ARP table (ping sweep) and then reading it. Pure stdlib.

LAB RULE: Your own network only. This is the "who is in my house?" list.

HOW TO USE: fill in CONFIG, then run:  python3 04_arp_scanner.py
"""
import ipaddress
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor

# ================= CONFIG — FILL IN YOUR INFO =================
NETWORK = "192.168.1.0/24"  # YOUR subnet
WORKERS = 50
# ===============================================================

# A tiny built-in "who makes that?" table for common first-3-bytes (OUI).
VENDORS = {"00:50:56": "VMware VM", "08:00:27": "VirtualBox VM",
           "b8:27:eb": "Raspberry Pi", "dc:a6:32": "Raspberry Pi",
           "00:1b:44": "SanDisk", "f0:18:98": "Apple", "3c:22:fb": "Apple"}


def warm_up(ip):
    subprocess.run(["ping", "-c", "1", "-W", "1", str(ip)],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def read_arp_table():
    """Ask the system who it has talked to lately: /proc/net/arp."""
    devices = []
    try:
        lines = open("/proc/net/arp").read().splitlines()[1:]
        for line in lines:
            parts = line.split()
            ip, mac = parts[0], parts[3]
            if mac != "00:00:00:00:00:00":
                devices.append((ip, mac))
    except FileNotFoundError:  # not Linux? fall back to the arp command
        out = subprocess.run(["arp", "-a"], capture_output=True, text=True).stdout
        for ip, mac in re.findall(r"\(([\d.]+)\) at ([0-9a-f:]+)", out):
            devices.append((ip, mac))
    return devices


def main():
    net = ipaddress.ip_network(NETWORK, strict=False)
    print(f"Warming up the ARP table on {NETWORK}…")
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        list(pool.map(warm_up, net.hosts()))
    devices = sorted(read_arp_table(),
                     key=lambda d: tuple(int(x) for x in d[0].split(".")))
    print(f"\n {'IP ADDRESS':<16} {'MAC ADDRESS':<19} GUESS")
    print(" " + "-" * 55)
    for ip, mac in devices:
        guess = VENDORS.get(mac[:8].lower(), "")
        print(f" {ip:<16} {mac:<19} {guess}")
    print(f"\n {len(devices)} device(s) on your network.")


if __name__ == "__main__":
    main()
