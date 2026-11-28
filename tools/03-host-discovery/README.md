# 03 — Host Discovery Sweep

**What it does:** Finds which addresses on your network are alive, using ping with a fast TCP-knock fallback.

**What it teaches:** Subnets and CIDR notation, ping sweeps, and checking many hosts at once with worker threads.

## Usage

```bash
python3 03_host_discovery.py
```

Edit CONFIG (your subnet, e.g. 192.168.1.0/24). Your own network only.

Every script has a **CONFIG block** at the top — fill in your own info where it says, save, and run. Defaults point at your own machine (127.0.0.1) or your own network wherever a target is needed.

## ⚖️ The one rule

**Your machines. Your network. Your websites.** Only run this against systems you own or have written permission to test. That is not fine print — it is the whole profession.

---

*From **Python Tools for Hackers** by [Hackbydoing Academy](https://hackbydoing.com) — learn to build this tool from scratch, step by step, in the course. Standalone course: [beacons.ai/learn2cyber](https://beacons.ai/learn2cyber).*
