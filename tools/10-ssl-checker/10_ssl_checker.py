#!/usr/bin/env python3
"""
TOOL 10 — SSL CERTIFICATE CHECKER
Inspects a site's ID card: who issued the certificate, which names it
covers, and — the one that bites everyone — how many days until it
expires. Built to run on YOUR sites before they embarrass you.

HOW TO USE: fill in CONFIG, then run:  python3 10_ssl_checker.py
"""
import socket
import ssl
from datetime import datetime, timezone

# ================= CONFIG — FILL IN YOUR INFO =================
HOSTS = ["example.com"]     # sites YOU OWN (add as many as you like)
PORT = 443
WARN_DAYS = 30              # shout when fewer than this many days remain
# ===============================================================


def check(host):
    ctx = ssl.create_default_context()
    with socket.create_connection((host, PORT), timeout=6) as raw:
        with ctx.wrap_socket(raw, server_hostname=host) as tls:
            cert = tls.getpeercert()
            version = tls.version()
    expiry = datetime.strptime(cert["notAfter"], "%b %d %H:%M:%S %Y %Z")
    expiry = expiry.replace(tzinfo=timezone.utc)
    days = (expiry - datetime.now(timezone.utc)).days
    issuer = dict(x[0] for x in cert["issuer"]).get("organizationName", "?")
    names = [v for k, v in cert.get("subjectAltName", []) if k == "DNS"]
    return issuer, expiry, days, names, version


def main():
    for host in HOSTS:
        print("=" * 58)
        print(f" {host}")
        print("=" * 58)
        try:
            issuer, expiry, days, names, version = check(host)
        except Exception as err:
            print(f" [!] Could not check: {err}\n")
            continue
        print(f" Issued by : {issuer}")
        print(f" Covers    : {', '.join(names[:4])}")
        print(f" Protocol  : {version}")
        print(f" Expires   : {expiry:%Y-%m-%d}  ({days} days left)")
        if days < 0:
            print(" STATUS    : EXPIRED — browsers are warning your visitors!")
        elif days <= WARN_DAYS:
            print(f" STATUS    : RENEW SOON — under {WARN_DAYS} days!")
        else:
            print(" STATUS    : Healthy")
        print()


if __name__ == "__main__":
    main()
