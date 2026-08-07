#!/usr/bin/env python3

key = "A"

code = """
key = "B"
def test():
    print(key)
test()
"""

exec(compile(code, '<string>', 'exec'), globals(), {})
