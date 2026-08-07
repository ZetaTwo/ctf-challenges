#!/usr/bin/env python3

key = "SECRET 1"

code = """
key = "SECRET 2"

def D():
    print(key)
    return key

mac = D()
"""

c = {}
a = exec(compile(code, '<string>', 'exec'), globals(), c)
#print(mac)
print(c)
b = exec(compile(code, '<string>', 'exec'), globals())
print(mac)
print(a, b)
