# 05 — Packet Sniffer

**What it does:** Watches packets fly past your machine and prints a plain-English summary: who talked to whom, on which port, using which protocol.

**What it teaches:** Raw sockets and peeling apart IP/TCP/UDP headers by hand — the moment packets stop being magic.

## Usage

```bash
sudo python3 05_packet_sniffer.py
```

Needs admin rights (raw sockets). Sniff only your own machine's traffic, on your own network.

Every script has a **CONFIG block** at the top — fill in your own info where it says, save, and run. Defaults point at your own machine (127.0.0.1) or your own network wherever a target is needed.

## ⚖️ The one rule

**Your machines. Your network. Your websites.** Only run this against systems you own or have written permission to test. That is not fine print — it is the whole profession.

---

*From **Python Tools for Hackers** by [Hackbydoing Academy](https://hackbydoing.com) — learn to build this tool from scratch, step by step, in the course. Standalone course: [beacons.ai/learn2cyber](https://beacons.ai/learn2cyber).*
