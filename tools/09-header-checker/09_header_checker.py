#!/usr/bin/env python3
"""
TOOL 09 — HTTP SECURITY HEADER CHECKER
Asks YOUR website for its "safety equipment list" — the security headers
that tell browsers how to protect visitors — and grades what's missing.

LAB RULE: Check sites YOU OWN (a local test site counts!).

HOW TO USE: fill in CONFIG, then run:  python3 09_header_checker.py
"""
import urllib.request
import urllib.error

# ================= CONFIG — FILL IN YOUR INFO =================
URL = "http://127.0.0.1:8000"    # YOUR website
# ===============================================================

# header -> (why it matters, in plain words)
WANTED = {
    "Strict-Transport-Security": "Forces HTTPS, so nobody can downgrade visitors to plain HTTP.",
    "Content-Security-Policy": "Whitelists what scripts may run — the big anti-XSS shield.",
    "X-Content-Type-Options": "Stops browsers guessing file types (a classic upload trick).",
    "X-Frame-Options": "Stops other sites framing yours inside theirs (clickjacking).",
    "Referrer-Policy": "Controls how much of your URL leaks to other sites.",
    "Permissions-Policy": "Switches off browser features (camera, mic) your site doesn't need.",
}


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": "HeaderCheck-Lab"})
    try:
        with urllib.request.urlopen(req, timeout=6) as resp:
            headers = resp.headers
            status = resp.status
    except urllib.error.URLError as err:
        raise SystemExit(f"[!] Could not reach {URL}: {err}")

    print(f"Checked {URL} — HTTP {status}\n")
    score = 0
    for header, why in WANTED.items():
        value = headers.get(header)
        if value:
            score += 1
            print(f" [OK]      {header}: {value[:60]}")
        else:
            print(f" [MISSING] {header}")
            print(f"           Why it matters: {why}")
    print(f"\n Score: {score}/{len(WANTED)} safety headers present.")
    if headers.get("Server"):
        print(f" Note: the server also advertises itself as '{headers['Server']}'"
              " — version banners are free info for attackers.")


if __name__ == "__main__":
    main()
