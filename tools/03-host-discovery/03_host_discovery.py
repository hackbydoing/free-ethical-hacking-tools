#!/usr/bin/env python3
"""
TOOL 03 — HOST DISCOVERY SWEEP
Finds which addresses on YOUR network are alive, by politely pinging each
one (with a fast TCP knock as a fallback for machines that ignore ping).

LAB RULE: Sweep only YOUR OWN network (your home/lab subnet).

HOW TO USE: fill in CONFIG, then run:  python3 03_host_discovery.py
"""
import ipaddress
import socket
import subprocess
from concurrent.futures import ThreadPoolExecutor

# ================= CONFIG — FILL IN YOUR INFO =================
NETWORK = "192.168.1.0/24"  # YOUR subnet. "/24" = the last number changes.
WORKERS = 50                # how many addresses to check at the same time
PROBE_PORT = 80             # fallback knock port if ping stays silent
# ===============================================================


def ping(ip):
    """One quiet ping. Returns True when the host answers."""
    result = subprocess.run(
        ["ping", "-c", "1", "-W", "1", str(ip)],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return result.returncode == 0


def tcp_alive(ip, port):
    """Fallback: knock on a common port — any answer means 'alive'."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)
    try:
        return sock.connect_ex((str(ip), port)) in (0, 111)  # open OR refused = alive
    finally:
        sock.close()


def check(ip):
    if ping(ip) or tcp_alive(ip, PROBE_PORT):
        try:
            name = socket.gethostbyaddr(str(ip))[0]
        except socket.herror:
            name = "(no name)"
        return (str(ip), name)
    return None


def main():
    net = ipaddress.ip_network(NETWORK, strict=False)
    hosts = list(net.hosts())
    print(f"Sweeping {NETWORK} — {len(hosts)} addresses…")
    alive = []
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        for result in pool.map(check, hosts):
            if result:
                alive.append(result)
                print(f" [+] {result[0]:<16} {result[1]}")
    print(f"\nDone. {len(alive)} live host(s) found.")


if __name__ == "__main__":
    main()
