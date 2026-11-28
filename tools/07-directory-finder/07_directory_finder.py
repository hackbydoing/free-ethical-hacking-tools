#!/usr/bin/env python3
"""
TOOL 07 — DIRECTORY FINDER
Asks YOUR OWN website for a list of common paths (/admin, /backup,
/robots.txt …) and reports which ones answer — forgotten corners included.

LAB RULE: Only point this at websites YOU OWN or run locally
(e.g. http://127.0.0.1:8000). Be gentle: it makes real requests.

HOW TO USE: fill in CONFIG, then run:  python3 07_directory_finder.py
"""
import urllib.request
import urllib.error

# ================= CONFIG — FILL IN YOUR INFO =================
BASE_URL = "http://127.0.0.1:8000"   # YOUR site (a local test site is perfect)
PATHS = ["admin", "login", "backup", "backups", "old", "test", "dev",
         "robots.txt", "sitemap.xml", ".git/HEAD", "config.php",
         "phpinfo.php", "uploads", "images", "api", "dashboard",
         "wp-admin", "server-status", ".env"]
TIMEOUT = 4
# ===============================================================

INTERESTING = {200: "exists — look at it", 301: "redirects somewhere",
               302: "redirects somewhere", 401: "locked (password) — exists!",
               403: "forbidden — exists, but blocked"}


def probe(url):
    req = urllib.request.Request(url, headers={"User-Agent": "DirFinder-Lab"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            return resp.status
    except urllib.error.HTTPError as err:
        return err.code
    except urllib.error.URLError:
        return None


def main():
    print(f"Checking {len(PATHS)} paths on {BASE_URL}\n")
    for path in PATHS:
        url = f"{BASE_URL.rstrip('/')}/{path}"
        status = probe(url)
        if status in INTERESTING:
            print(f" [{status}] /{path:<16} {INTERESTING[status]}")
        elif status is None:
            print(f" [---] /{path:<16} no answer (site down?)")
    print("\n404s are hidden — they mean 'not there', which is good news.")


if __name__ == "__main__":
    main()
