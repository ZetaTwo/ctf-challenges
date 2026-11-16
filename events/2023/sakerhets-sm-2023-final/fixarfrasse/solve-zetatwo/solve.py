#!/usr/bin/env python3

import sys

import requests
import urllib3

urllib3.disable_warnings()

BASE_URL = sys.argv[1] if len(sys.argv) > 1 else 'https://localhost:5000'

with open('../src/vuln/index.php', 'r') as fin:
    vuln_file = fin.read()

with open('patched.php', 'r') as fin:
    patched_file = fin.read()

r = requests.post(BASE_URL + '/evaluate', files = {'file': ('index.php', vuln_file)}, verify=False)
print(r.text)

r = requests.post(BASE_URL + '/evaluate', files = {'file': ('index.php', patched_file)}, verify=False)
print(r.text)