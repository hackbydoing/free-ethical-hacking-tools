#!/usr/bin/env python3
"""
TOOL 20 — EMAIL HEADER ANALYZER
Every email carries a hidden travel diary (its headers). This tool
reads it: the real path the mail took, and whether it passed the
anti-spoofing checks (SPF, DKIM, DMARC). Your #1 phishing detector.

HOW TO USE: paste a suspicious email's raw headers into a file,
fill in CONFIG, then run:  python3 20_email_header_analyzer.py
(In Gmail: open the mail → ⋮ → "Show original". Copy the top block.)
"""
import email
import re

# ================= CONFIG — FILL IN YOUR INFO =================
HEADER_FILE = "headers.txt"  # raw headers of an email sent TO YOU
# ===============================================================


def main():
    raw = open(HEADER_FILE, encoding="utf-8", errors="ignore").read()
    msg = email.message_from_string(raw)
    print("=" * 58)
    print(" EMAIL HEADER REPORT")
    print("=" * 58)
    print(f" From (shown) : {msg.get('From')}")
    print(f" Reply-To     : {msg.get('Reply-To', '(same as From)')}")
    print(f" Return-Path  : {msg.get('Return-Path', '(none)')}")
    print(f" Subject      : {msg.get('Subject')}")
    print(f" Message-ID   : {msg.get('Message-ID')}")

    print("\n The journey (newest hop first):")
    for hop in msg.get_all("Received", []):
        print(f"   <- {hop[:90]}")

    auth = msg.get("Authentication-Results", "")
    print("\n Anti-spoofing checks:")
    if auth:
        for check in ("spf", "dkim", "dmarc"):
            result = re.search(rf"{check}=(\w+)", auth)
            verdict = result.group(1) if result else "not reported"
            mark = "OK " if verdict == "pass" else "!! "
            print(f"   [{mark}] {check.upper():<6} {verdict}")
    else:
        print("   No Authentication-Results header — treat with suspicion.")

    from_addr = (msg.get("From") or "").lower()
    reply_addr = (msg.get("Reply-To") or "").lower()
    if reply_addr and reply_addr not in from_addr and from_addr not in reply_addr:
        print("\n [!] Reply-To points somewhere DIFFERENT from From —")
        print("     a classic phishing move: replies go to the attacker.")
    print("\n Rule of thumb: any FAIL above + an urgent story in the mail")
    print(" = delete it and report it. Never 'verify' by replying.")


if __name__ == "__main__":
    main()
