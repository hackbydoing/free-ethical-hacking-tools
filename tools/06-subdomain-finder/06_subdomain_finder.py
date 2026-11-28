#!/usr/bin/env python3
"""
TOOL 06 — SUBDOMAIN FINDER
Tries a wordlist of common names in front of YOUR domain (mail., dev.,
test. …) and reports which ones actually exist in DNS.

LAB RULE: Run it against domains YOU OWN. Forgotten subdomains of your
own sites are exactly what this is for.

HOW TO USE: fill in CONFIG, then run:  python3 06_subdomain_finder.py
"""
import socket
from concurrent.futures import ThreadPoolExecutor

# ================= CONFIG — FILL IN YOUR INFO =================
DOMAIN = "example.com"      # a domain YOU OWN
WORDLIST = ["www", "mail", "dev", "test", "staging", "api", "blog",
            "shop", "admin", "vpn", "ftp", "ns1", "ns2", "old", "beta",
            "portal", "app", "docs", "status", "cdn"]
WORKERS = 20
# ===============================================================


def check(name):
    fqdn = f"{name}.{DOMAIN}"
    try:
        ip = socket.gethostbyname(fqdn)
        return (fqdn, ip)
    except socket.gaierror:
        return None


def main():
    print(f"Hunting subdomains of {DOMAIN} ({len(WORDLIST)} names)…\n")
    found = []
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        for result in pool.map(check, WORDLIST):
            if result:
                found.append(result)
                print(f" [+] {result[0]:<35} {result[1]}")
    print(f"\nDone. {len(found)} subdomain(s) exist.")
    print("Tip: any you don't recognise are worth investigating first.")


if __name__ == "__main__":
    main()
