#!/bin/sh
python -m compileall .
mv dedsnek.pyc dedsnek
rm generate_flag.pyc
