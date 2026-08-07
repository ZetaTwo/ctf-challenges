#!/bin/sh

mkdir -p dist
python3 build.py > challenge.py
python3 obfuscator.py challenge.py
mv challenge.obf.pyc dist/malware.pyc
cd dist
tar czf ../dist.tgz malware.pyc
cd -
