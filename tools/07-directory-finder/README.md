# 07 — Directory Finder

**What it does:** Asks your own website for common paths (/admin, /backup, /robots.txt …) and reports which ones answer.

**What it teaches:** HTTP status codes and web content discovery — including the forgotten corners (.env, .git/HEAD, backups) that leak the most.

## Usage

```bash
python3 07_directory_finder.py
```

Edit CONFIG (your site — a local test site on 127.0.0.1 is perfect). It makes real requests; be gentle.

Every script has a **CONFIG block** at the top — fill in your own info where it says, save, and run. Defaults point at your own machine (127.0.0.1) or your own network wherever a target is needed.

## ⚖️ The one rule

**Your machines. Your network. Your websites.** Only run this against systems you own or have written permission to test. That is not fine print — it is the whole profession.

---

*From **Python Tools for Hackers** by [Hackbydoing Academy](https://hackbydoing.com) — learn to build this tool from scratch, step by step, in the course. Standalone course: [beacons.ai/learn2cyber](https://beacons.ai/learn2cyber).*
