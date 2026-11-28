# 25 — Vulnerability Banner Checker

**What it does:** Grabs the banners on your servers, compares the versions against a table of known-bad releases, and prints the patch guidance for anything that matches.

**What it teaches:** How banner data becomes a patch list. The built-in table is a teaching sample — real work means checking the vendor's current advisories.

## Usage

```bash
python3 25_vuln_banner_checker.py
```

Edit CONFIG (your own servers only).

Every script has a **CONFIG block** at the top — fill in your own info where it says, save, and run. Defaults point at your own machine (127.0.0.1) or your own network wherever a target is needed.

## ⚖️ The one rule

**Your machines. Your network. Your websites.** Only run this against systems you own or have written permission to test. That is not fine print — it is the whole profession.

---

*From **Python Tools for Hackers** by [Hackbydoing Academy](https://hackbydoing.com) — learn to build this tool from scratch, step by step, in the course. Standalone course: [beacons.ai/learn2cyber](https://beacons.ai/learn2cyber).*
