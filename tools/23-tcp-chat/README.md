# 23 — TCP Client/Server Chat

**What it does:** Two small programs that talk to each other over a socket — the "hello world" of network programming.

**What it teaches:** The socket idea everything else in this repo is a variation on: scanners, grabbers, and sniffers all start here.

## Usage

```bash
python3 23_tcp_chat.py server
```

Terminal 1: `python3 23_tcp_chat.py server` · Terminal 2: `python3 23_tcp_chat.py client`. On your own machine or between your own lab VMs.

Every script has a **CONFIG block** at the top — fill in your own info where it says, save, and run. Defaults point at your own machine (127.0.0.1) or your own network wherever a target is needed.

## ⚖️ The one rule

**Your machines. Your network. Your websites.** Only run this against systems you own or have written permission to test. That is not fine print — it is the whole profession.

---

*From **Python Tools for Hackers** by [Hackbydoing Academy](https://hackbydoing.com) — learn to build this tool from scratch, step by step, in the course. Standalone course: [beacons.ai/learn2cyber](https://beacons.ai/learn2cyber).*
