# 24 — System Info & Process Monitor

**What it does:** A health report for your machine: system facts, the hungriest processes, and listening network ports.

**What it teaches:** Reading /proc on Linux and enumerating processes and ports with the standard library only — the three places trouble shows up first.

## Usage

```bash
python3 24_system_monitor.py
```

No CONFIG needed — just run it.

Every script has a **CONFIG block** at the top — fill in your own info where it says, save, and run. Defaults point at your own machine (127.0.0.1) or your own network wherever a target is needed.

## ⚖️ The one rule

**Your machines. Your network. Your websites.** Only run this against systems you own or have written permission to test. That is not fine print — it is the whole profession.

---

*From **Python Tools for Hackers** by [Hackbydoing Academy](https://hackbydoing.com) — learn to build this tool from scratch, step by step, in the course. Standalone course: [beacons.ai/learn2cyber](https://beacons.ai/learn2cyber).*
