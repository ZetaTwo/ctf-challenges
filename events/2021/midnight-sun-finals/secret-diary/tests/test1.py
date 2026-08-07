#!/usr/bin/env python3

def my_decorator(f):
    print('B')
    return f

code = """
def my_decorator(f):
    print('A')
    return f

class B:
    @staticmethod
    @my_decorator
    def C():
        return True

B.C()
"""

exec(compile(code, '<string>', 'exec'), globals(), {})
#exec(compile(code, '<string>', 'exec'), globals())
