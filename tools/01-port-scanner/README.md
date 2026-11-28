# 01 — Port Scanner

**What it does:** Knocks on a machine's ports and reports which ones are open, with plain-English service names.

**What it teaches:** TCP sockets, connect scans, timeouts, and how to read a scan like a defender.

## Usage

```bash
python3 01_port_scanner.py
```

Edit the CONFIG block first (target, ports). Start with 127.0.0.1 — your own machine.

Every script has a **CONFIG block** at the top — fill in your own info where it says, save, and run. Defaults point at your own machine (127.0.0.1) or your own network wherever a target is needed.

## ⚖️ The one rule

**Your machines. Your network. Your websites.** Only run this against systems you own or have written permission to test. That is not fine print — it is the whole profession.

---

*From **Python Tools for Hackers** by [Hackbydoing Academy](https://hackbydoing.com) — learn to build this tool from scratch, step by step, in the course. Standalone course: [beacons.ai/learn2cyber](https://beacons.ai/learn2cyber).*
