#!/bin/sh

gcc -O2 -o maze program.c maze-node.c util.c maze-generator.c -Wall -Wpedantic -U_FORTIFY_SOURCE -D_FORTIFY_SOURCE=0
strip maze

docker-compose build
docker container create --name extract pwn-maze_pwn_maze:latest
mkdir -p dist
docker cp extract:/home/ctf/chall dist/maze
docker cp --follow-link extract:/lib/x86_64-linux-gnu/libc.so.6 dist/libc.so.6
tar czvf maze.tgz dist
rm -rf dist
