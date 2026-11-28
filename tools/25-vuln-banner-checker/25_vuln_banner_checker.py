#!/usr/bin/env python3
"""
TOOL 25 — VULNERABILITY BANNER CHECKER
Takes Tool 02's idea to its conclusion: grab the banners on YOUR
servers, compare the versions against a table of known-bad releases,
and print the patch guidance for anything that matches.

LAB RULE: Your own servers only. The table is a TEACHING sample —
real work means checking the vendor's current advisories.

HOW TO USE: fill in CONFIG, then run:  python3 25_vuln_banner_checker.py
"""
import re
import socket

# ================= CONFIG — FILL IN YOUR INFO =================
TARGET = "127.0.0.1"        # a server YOU OWN
PORTS = "22,80,21,3306"
# ===============================================================

# (pattern in banner, what is wrong, what to do) — sample teaching table.
KNOWN_BAD = [
    (r"OpenSSH[_/]7\.[0-4]", "OpenSSH 7.0–7.4 — old; user-enumeration era bugs.",
     "Upgrade OpenSSH to the current stable your distro ships."),
    (r"Apache/2\.2\.", "Apache 2.2 — end-of-life since 2018, unpatched.",
     "Migrate to Apache 2.4 (current) and re-test."),
    (r"Apache/2\.4\.49", "Apache 2.4.49 — famous path-traversal/RCE (CVE-2021-41773).",
     "Patch to 2.4.51+ immediately."),
    (r"vsFTPd 2\.3\.4", "vsFTPd 2.3.4 — the backdoored release (CVE-2011-2523).",
     "Replace at once; that build shipped with a built-in backdoor."),
    (r"Microsoft-IIS/6\.0", "IIS 6.0 — unsupported since 2015.",
     "Move the site to a supported Windows Server / IIS 10+."),
    (r"MySQL 5\.5\.", "MySQL 5.5 — end-of-life since 2018.",
     "Upgrade to MySQL 8.x and rotate the database passwords."),
]


def grab(target, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(3)
    try:
        sock.connect((target, port))
        try:
            data = sock.recv(1024)
        except socket.timeout:
            data = b""
        if not data:
            sock.sendall(b"HEAD / HTTP/1.0\r\n\r\n")
            data = sock.recv(1024)
        return data.decode(errors="ignore").strip()
    except OSError:
        return None
    finally:
        sock.close()


def main():
    print(f"Checking banners on {TARGET} against the known-bad table…\n")
    findings = 0
    for part in PORTS.split(","):
        port = int(part.strip())
        banner = grab(TARGET, port)
        if not banner:
            print(f" Port {port:<6}: no banner (closed or silent)")
            continue
        print(f" Port {port:<6}: {banner.splitlines()[0][:70]}")
        for pattern, problem, fix in KNOWN_BAD:
            if re.search(pattern, banner):
                findings += 1
                print(f"   [!!] MATCH: {problem}")
                print(f"        PATCH: {fix}")
    print(f"\n{findings} known-bad match(es). No match is not a clean bill")
    print("of health — it only means the banner isn't in this small table.")


if __name__ == "__main__":
    main()
