#!/bin/sh
python3 build.py
python3 -m compileall .
mv __pycache__/challenge.cpython-36.pyc snek
rm -rf __pycache__
tar czvf snek-dist.tgz snek
