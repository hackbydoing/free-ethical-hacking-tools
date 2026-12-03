# 25 Free Ethical Hacking Tools in Python 🐍🛡️

**Real, runnable Python tools for learning ethical hacking — free, no catch.**
A port scanner, a banner grabber, a packet sniffer, a log analyzer, a brute-force *detector*, and 20 more. Every tool is a single standalone script with a plain-English CONFIG block: fill in your info, save, run.

Built for **beginners learning ethical hacking on their own lab machines** — your laptop, your home network, your own test VMs and websites.

> ⚖️ **The one rule: your machines, your network, your websites.**
> Every tool here is for systems you **own** or have **written permission** to test. Scanning, probing, or cracking anything that isn't yours is illegal in most places and is not what this repo teaches. Ethical hacking starts with permission — that's the whole profession.

## 🎓 Learn the skills behind these tools — free, in your browser

These tools are the *practice set*. The lessons that teach you what they do,
why they work, and how defenders catch them live at
**[Hackbydoing Academy](https://hackbydoing.com)**:

- 🗺️ **Start with the roadmap:** [Learn Ethical Hacking — the beginner's step-by-step guide](https://hackbydoing.com/learn-ethical-hacking.html)
- 🆓 **[Free in-browser nmap lab](https://hackbydoing.com/nmap-lab.html)** — run your first scan in a simulated network, zero install
- 🆓 **[Free guided hunts](https://hackbydoing.com/free-hunts.html)** — bug-bounty-style challenges with step-by-step guidance
- 🆓 **[129 plain-English tool guides](https://hackbydoing.com/guides/)** — nmap, Wireshark, Hydra, John, sqlmap and more, every flag explained
- 🆓 **[Free cheat sheets](https://hackbydoing.com/downloads.html)** — the 6 PRO sheets (cybersecurity checklist, Python, Kali, escalation, scope, spotting)
- 🎓 **The full academy** — 185 hands-on rooms, 8 learning paths, and a SOC Attack Simulator. Founding rate $9.99/mo for the first 500 members.

**Start with the tools here → understand them in the guides → master them in the labs.**

## 🚀 Quick start

```bash
git clone <this-repo-url>
cd tools/01-port-scanner
python3 01_port_scanner.py
```

1. Pick a tool from the table below and open its folder.
2. Open the `.py` file and fill in the **CONFIG block** at the top (targets default to your own machine, 127.0.0.1).
3. Run it. Most tools need nothing but Python 3 — the only exception is Tool 08 (DNS Recon), which needs one free library: `pip install dnspython`. Tool 05 (Packet Sniffer) needs admin rights: `sudo`.

## 🧰 The 25 tools

| # | Tool | What it does |
|---|------|--------------|
| 01 | [Port Scanner](tools/01-port-scanner/) | Knocks on a machine's ports and reports which ones are open, with plain-English service names. |
| 02 | [Banner Grabber](tools/02-banner-grabber/) | Connects to a service and reads its banner — the greeting that usually announces the software and version. |
| 03 | [Host Discovery Sweep](tools/03-host-discovery/) | Finds which addresses on your network are alive, using ping with a fast TCP-knock fallback. |
| 04 | [ARP Network Scanner](tools/04-arp-scanner/) | Lists every device on your local network with IP + MAC address, and guesses the maker from the MAC prefix. |
| 05 | [Packet Sniffer](tools/05-packet-sniffer/) | Watches packets fly past your machine and prints a plain-English summary: who talked to whom, on which port, using which protocol. |
| 06 | [Subdomain Finder](tools/06-subdomain-finder/) | Tries a wordlist of common names in front of your domain (mail., dev., test. …) and reports which ones exist in DNS. |
| 07 | [Directory Finder](tools/07-directory-finder/) | Asks your own website for common paths (/admin, /backup, /robots.txt …) and reports which ones answer. |
| 08 | [DNS Recon Tool](tools/08-dns-recon/) | Reads a domain's public DNS records: where the site lives (A), who handles its email (MX), and its anti-spoofing settings (SPF/DMARC). |
| 09 | [HTTP Security Header Checker](tools/09-header-checker/) | Asks your website for its security headers and grades what is missing, explaining each one in plain words. |
| 10 | [SSL Certificate Checker](tools/10-ssl-checker/) | Inspects a site's certificate: who issued it, which names it covers, and how many days until it expires. |
| 11 | [Hash Generator & Identifier](tools/11-hash-tool/) | Makes a hash (fingerprint) of any text or file, and takes an educated guess at what produced a mystery hash. |
| 12 | [Hash Cracker (Lab Edition)](tools/12-hash-cracker/) | Tries every word in a wordlist against lab hashes you made yourself, proving on your own data why weak passwords fall in seconds. |
| 13 | [Password Generator](tools/13-password-generator/) | Makes genuinely random passwords and passphrases using Python's `secrets` module — the one built for exactly this job. |
| 14 | [Password Strength Auditor](tools/14-password-auditor/) | Grades a password the way an attacker sees it: length, variety, and whether it appears in lists of known/common passwords. |
| 15 | [Wordlist Generator](tools/15-wordlist-generator/) | Builds targeted wordlists from base words: case variants, year and symbol suffixes, and leetspeak. |
| 16 | [Log File Analyzer](tools/16-log-analyzer/) | Reads a web server access log and answers the defender's first questions: who showed up most, what did they ask for, who got errors or was poking around. |
| 17 | [Brute-Force Detector](tools/17-bruteforce-detector/) | Reads your server's login log (auth.log) and raises the alarm when one address fails to log in over and over. |
| 18 | [File Integrity Monitor](tools/18-file-integrity/) | Fingerprints (SHA-256) every file in a folder you care about. Run it again later and it reports exactly what changed, appeared, or vanished. |
| 19 | [Website Change Monitor](tools/19-website-monitor/) | Visits your website, fingerprints the page, and keeps the fingerprint — so a defacement, injected junk, or a vanished page gets noticed fast. |
| 20 | [Email Header Analyzer](tools/20-email-header-analyzer/) | Reads an email's hidden travel diary (its headers): the real path the mail took, and whether it passed SPF, DKIM, and DMARC. |
| 21 | [MAC Address Changer](tools/21-mac-changer/) | Changes the hardware address your network card presents — the trick behind "the hotel Wi-Fi remembered my laptop". |
| 22 | [Wi-Fi Scanner](tools/22-wifi-scanner/) | Lists the Wi-Fi networks your machine can hear: names, signal strength, channel, and what kind of lock each one uses. |
| 23 | [TCP Client/Server Chat](tools/23-tcp-chat/) | Two small programs that talk to each other over a socket — the "hello world" of network programming. |
| 24 | [System Info & Process Monitor](tools/24-system-monitor/) | A health report for your machine: system facts, the hungriest processes, and listening network ports. |
| 25 | [Vulnerability Banner Checker](tools/25-vuln-banner-checker/) | Grabs the banners on your servers, compares the versions against a table of known-bad releases, and prints the patch guidance for anything that matches. |

Recon and analysis tools (01–10) teach you how networks and services actually talk. Password and wordlist tools (11–15) prove — on your own lab data — why weak passwords fall. Defense tools (16–20) build the alarms. System tools (21–25) round out the kit every tester reaches for.

## 📚 Free cheat sheets

Six full-color professional cheat sheets live in [`docs/`](docs/) — a cybersecurity checklist, Python and Kali references, a privilege-escalation sheet, and two bug-bounty field guides. Free to keep.

## 🎓 Want to learn how to BUILD each of these from scratch?

Using a tool is step one. **Understanding it — line by line, well enough to write your own — is the actual skill.** That's what the course is for:

**[Hackbydoing Academy](https://hackbydoing.com)** — 185 hands-on rooms, live practice ranges (including a full simulated bug-bounty range), and the complete **Python Tools for Hackers** course, where every tool in this repo is built step by step: plain words first, an everyday analogy, then the real code — with a defender's lesson (how each technique is detected and stopped) paired with every attack.

Prefer the standalone course on its own? **[Python Tools for Hackers at beacons.ai/learn2cyber](https://beacons.ai/learn2cyber)** — all 25 tools as full build-along chapters, plus the pre-built pack, cheat sheets, and flashcards.

## 📄 License

MIT — see [LICENSE](LICENSE). Use the code, learn from it, build on it. The one rule above still applies: your own systems only.

*Made by Hackbydoing Academy — learn by doing.*
