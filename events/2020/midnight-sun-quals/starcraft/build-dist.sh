#!/bin/sh

mkdir -p dist
cp INSTRUCTIONS.md dist/
cp sc-materials/Starcraft.1.16.1.eudenable.patch dist/Starcraft.1.16.1.patch
cp challenge-setup/install_gateway.bat dist/
tar czvf starcraft1-dist.tgz dist
rm -rf dist
