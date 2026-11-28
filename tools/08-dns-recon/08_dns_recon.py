#!/usr/bin/env python3
"""
TOOL 08 — DNS RECON TOOL
Reads the public "phone book" records of a domain: where the website
lives (A), who handles its email (MX), and the anti-spoofing settings
(SPF/DMARC in TXT records) that protect it.

LAB RULE: DNS records are public by design — but practise on YOUR domains.

HOW TO USE: fill in CONFIG, then run:  python3 08_dns_recon.py
Needs the free dnspython library:  pip install dnspython
"""
import socket

# ================= CONFIG — FILL IN YOUR INFO =================
DOMAIN = "example.com"      # start with a domain YOU OWN
# ===============================================================

try:
    import dns.resolver
except ImportError:
    raise SystemExit("[!] Missing library. Run:  pip install dnspython")


def query(domain, record_type):
    try:
        answers = dns.resolver.resolve(domain, record_type, lifetime=5)
        return [r.to_text() for r in answers]
    except Exception:
        return []


def main():
    print("=" * 58)
    print(f" DNS RECORDS — {DOMAIN}")
    print("=" * 58)
    try:
        print(f" Main IP (A)      : {socket.gethostbyname(DOMAIN)}")
    except socket.gaierror:
        print(" Main IP (A)      : (none)")

    for rtype, label in [("AAAA", "IPv6 (AAAA)"), ("MX", "Email servers (MX)"),
                         ("NS", "Name servers (NS)"), ("SOA", "Authority (SOA)")]:
        rows = query(DOMAIN, rtype)
        if rows:
            print(f" {label:<18}: {rows[0]}")
            for extra in rows[1:]:
                print(f" {'':<18}  {extra}")

    txt = query(DOMAIN, "TXT")
    spf = [t for t in txt if "v=spf1" in t]
    dmarc = query(f"_dmarc.{DOMAIN}", "TXT")
    print("\n Email protection:")
    print(f"  SPF   : {'FOUND ' + spf[0] if spf else 'MISSING — anyone can spoof this domain!'}")
    print(f"  DMARC : {'FOUND ' + dmarc[0] if dmarc else 'MISSING — no policy against fake mail'}")
    print("\n Missing SPF/DMARC on YOUR domain = fix it today (see Defender box).")


if __name__ == "__main__":
    main()
