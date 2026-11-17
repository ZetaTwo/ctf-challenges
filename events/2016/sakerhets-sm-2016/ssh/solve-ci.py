#!/usr/bin/env python3
# CI solver for ssh: log in as level1/level1 (the credentials from the problem
# statement) and read the flag file in the home directory.
import sys

import paramiko

HOST = sys.argv[1] if len(sys.argv) > 1 else "localhost"
PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 22

cli = paramiko.SSHClient()
cli.set_missing_host_key_policy(paramiko.AutoAddPolicy())
cli.connect(HOST, port=PORT, username="level1", password="level1", timeout=30, banner_timeout=30)
_, stdout, _ = cli.exec_command("cat ~/flag.txt")
print(stdout.read().decode(errors="replace"))
cli.close()
