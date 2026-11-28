# 02 — Banner Grabber

**What it does:** Connects to a service and reads its banner — the greeting that usually announces the software and version.

**What it teaches:** Service fingerprinting: how attackers (and admins) learn exactly what is running before doing anything else.

## Usage

```bash
python3 02_banner_grabber.py
```

Edit CONFIG (target, ports). Works beautifully against your own lab VMs.

Every script has a **CONFIG block** at the top — fill in your own info where it says, save, and run. Defaults point at your own machine (127.0.0.1) or your own network wherever a target is needed.

## ⚖️ The one rule

**Your machines. Your network. Your websites.** Only run this against systems you own or have written permission to test. That is not fine print — it is the whole profession.

---

*From **Python Tools for Hackers** by [Hackbydoing Academy](https://hackbydoing.com) — learn to build this tool from scratch, step by step, in the course. Standalone course: [beacons.ai/learn2cyber](https://beacons.ai/learn2cyber).*
