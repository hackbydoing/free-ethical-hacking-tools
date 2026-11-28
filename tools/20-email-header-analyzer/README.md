# 20 — Email Header Analyzer

**What it does:** Reads an email's hidden travel diary (its headers): the real path the mail took, and whether it passed SPF, DKIM, and DMARC.

**What it teaches:** Your #1 phishing detector — how to prove where an email really came from. In Gmail: open the mail → ⋮ → "Show original".

## Usage

```bash
python3 20_email_header_analyzer.py
```

Edit CONFIG (a file with the raw headers of an email sent to you).

Every script has a **CONFIG block** at the top — fill in your own info where it says, save, and run. Defaults point at your own machine (127.0.0.1) or your own network wherever a target is needed.

## ⚖️ The one rule

**Your machines. Your network. Your websites.** Only run this against systems you own or have written permission to test. That is not fine print — it is the whole profession.

---

*From **Python Tools for Hackers** by [Hackbydoing Academy](https://hackbydoing.com) — learn to build this tool from scratch, step by step, in the course. Standalone course: [beacons.ai/learn2cyber](https://beacons.ai/learn2cyber).*
