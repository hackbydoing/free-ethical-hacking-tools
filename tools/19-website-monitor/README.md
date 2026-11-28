# 19 — Website Change Monitor

**What it does:** Visits your website, fingerprints the page, and keeps the fingerprint — so a defacement, injected junk, or a vanished page gets noticed fast.

**What it teaches:** Fetching and fingerprinting web pages, and storing state between runs so a script can "remember".

## Usage

```bash
python3 19_website_monitor.py
```

Edit CONFIG (your website). Made to run on a schedule.

Every script has a **CONFIG block** at the top — fill in your own info where it says, save, and run. Defaults point at your own machine (127.0.0.1) or your own network wherever a target is needed.

## ⚖️ The one rule

**Your machines. Your network. Your websites.** Only run this against systems you own or have written permission to test. That is not fine print — it is the whole profession.

---

*From **Python Tools for Hackers** by [Hackbydoing Academy](https://hackbydoing.com) — learn to build this tool from scratch, step by step, in the course. Standalone course: [beacons.ai/learn2cyber](https://beacons.ai/learn2cyber).*
