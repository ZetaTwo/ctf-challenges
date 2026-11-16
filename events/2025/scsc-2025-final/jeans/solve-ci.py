#!/usr/bin/env python3
# CI solver: feed the menu choices in the order that runs the per-character
# decrypt scripts in sequence (recorded in challenge.yml), then the flag()
# script, and the binary prints the flag. Runs against the handout binary.
import shutil
import subprocess

binary = shutil.copy("/handout/jeans", "/tmp/jeans")
subprocess.run(["chmod", "+x", binary], check=True)

# Order the scripts must be executed in; the last choice runs flag().
ORDER = [9, 21, 19, 39, 14, 35, 0, 32, 20, 25, 17, 30, 15, 33, 37, 11, 7, 2,
         27, 6, 38, 29, 8, 10, 12, 34, 24, 13, 3, 1, 16, 18, 31, 40, 26, 4,
         22, 5, 23, 28, 36]

stdin = "".join(f"{c}\n" for c in ORDER).encode()
out = subprocess.run([binary], input=stdin, capture_output=True).stdout
print(out.decode(errors="replace"))
