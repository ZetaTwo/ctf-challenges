#!/usr/bin/env python3
# CI solver: the binary self-decrypts its graph nodes while walking the path
# given as argv[1]; the documented correct path (challenge.yml) decrypts the
# flag and prints it. Runs against the handout binary.
import os
import subprocess

os.chmod("/handout/challenge.enc.elf", 0o755)
out = subprocess.run(["/handout/challenge.enc.elf", "BBIEBBAAA"], capture_output=True).stdout
print(out.decode(errors="replace"))
