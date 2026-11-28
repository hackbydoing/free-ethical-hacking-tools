# 09 — HTTP Security Header Checker

**What it does:** Asks your website for its security headers and grades what is missing, explaining each one in plain words.

**What it teaches:** The browser's safety equipment — HSTS, CSP, X-Frame-Options and friends — and the attack each one stops.

## Usage

```bash
python3 09_header_checker.py
```

Edit CONFIG (your website — a local test site counts).

Every script has a **CONFIG block** at the top — fill in your own info where it says, save, and run. Defaults point at your own machine (127.0.0.1) or your own network wherever a target is needed.

## ⚖️ The one rule

**Your machines. Your network. Your websites.** Only run this against systems you own or have written permission to test. That is not fine print — it is the whole profession.

---

*From **Python Tools for Hackers** by [Hackbydoing Academy](https://hackbydoing.com) — learn to build this tool from scratch, step by step, in the course. Standalone course: [beacons.ai/learn2cyber](https://beacons.ai/learn2cyber).*
