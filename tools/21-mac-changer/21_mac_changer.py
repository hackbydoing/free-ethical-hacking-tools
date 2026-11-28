#!/usr/bin/env python3
"""
TOOL 21 — MAC ADDRESS CHANGER (your own machine)
Changes the hardware address your network card presents — the trick
behind "the hotel Wi-Fi remembered my laptop". Safe by design: this
script PRINTS the commands and only runs them with --apply AND sudo.

LAB RULE: Your own machine, your own card. Some networks log MACs —
changing yours on a network you don't own can break their rules.

HOW TO USE:  python3 21_mac_changer.py            (preview only)
             sudo python3 21_mac_changer.py --apply
"""
import random
import re
import subprocess
import sys

# ================= CONFIG — FILL IN YOUR INFO =================
INTERFACE = "wlan0"         # YOUR network card (see it with: ip link)
NEW_MAC = ""                # "" = invent a random one; or type your own
# ===============================================================


def current_mac(iface):
    out = subprocess.run(["ip", "link", "show", iface],
                         capture_output=True, text=True).stdout
    match = re.search(r"link/ether ([0-9a-f:]{17})", out)
    return match.group(1) if match else "unknown"


def random_mac():
    # First byte: 02 = locally administered, unicast (the polite kind).
    return "02:%02x:%02x:%02x:%02x:%02x" % tuple(
        random.randint(0, 255) for _ in range(5))


def main():
    apply = "--apply" in sys.argv
    target = NEW_MAC or random_mac()
    print(f"Interface : {INTERFACE}")
    print(f"Current   : {current_mac(INTERFACE)}")
    print(f"New MAC   : {target}")
    commands = [["ip", "link", "set", INTERFACE, "down"],
                ["ip", "link", "set", INTERFACE, "address", target],
                ["ip", "link", "set", INTERFACE, "up"]]
    if not apply:
        print("\nPREVIEW ONLY. The commands would be:")
        for cmd in commands:
            print("  sudo " + " ".join(cmd))
        print("\nRun with --apply (and sudo) to really do it.")
        print("Restarting the card or rebooting restores the factory MAC.")
        return
    for cmd in commands:
        subprocess.run(cmd, check=True)
    print(f"\nDone. Card now presents as: {current_mac(INTERFACE)}")


if __name__ == "__main__":
    main()
