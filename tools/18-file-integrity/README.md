# 18 — File Integrity Monitor

**What it does:** Fingerprints (SHA-256) every file in a folder you care about. Run it again later and it reports exactly what changed, appeared, or vanished.

**What it teaches:** Hash baselines and change detection — how professionals spot a tampered website.

## Usage

```bash
python3 18_file_integrity.py
```

Edit CONFIG (a folder you own). First run builds the baseline; later runs compare against it.

Every script has a **CONFIG block** at the top — fill in your own info where it says, save, and run. Defaults point at your own machine (127.0.0.1) or your own network wherever a target is needed.

## ⚖️ The one rule

**Your machines. Your network. Your websites.** Only run this against systems you own or have written permission to test. That is not fine print — it is the whole profession.

---

*From **Python Tools for Hackers** by [Hackbydoing Academy](https://hackbydoing.com) — learn to build this tool from scratch, step by step, in the course. Standalone course: [beacons.ai/learn2cyber](https://beacons.ai/learn2cyber).*
