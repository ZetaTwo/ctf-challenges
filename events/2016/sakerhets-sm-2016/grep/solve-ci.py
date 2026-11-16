#!/usr/bin/env python3
# CI solver for grep: the handout is a huge username/password list; the known
# user is "carlsven" (problem statement), so grep that line for the password.
with open("/handout/passwords.txt", encoding="utf-8", errors="replace") as f:
    for line in f:
        if line.startswith("carlsven\t"):
            print(line.split("\t", 1)[1].strip())
            break
