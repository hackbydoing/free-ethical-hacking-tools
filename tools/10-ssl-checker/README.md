# 10 — SSL Certificate Checker

**What it does:** Inspects a site's certificate: who issued it, which names it covers, and how many days until it expires.

**What it teaches:** How TLS certificates work and why expiry day is the outage nobody saw coming.

## Usage

```bash
python3 10_ssl_checker.py
```

Edit CONFIG (sites you own — add as many as you like). Warns when fewer than 30 days remain.

Every script has a **CONFIG block** at the top — fill in your own info where it says, save, and run. Defaults point at your own machine (127.0.0.1) or your own network wherever a target is needed.

## ⚖️ The one rule

**Your machines. Your network. Your websites.** Only run this against systems you own or have written permission to test. That is not fine print — it is the whole profession.

---

*From **Python Tools for Hackers** by [Hackbydoing Academy](https://hackbydoing.com) — learn to build this tool from scratch, step by step, in the course. Standalone course: [beacons.ai/learn2cyber](https://beacons.ai/learn2cyber).*
