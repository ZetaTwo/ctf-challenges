#!/bin/sh

gcc -g -o maze program.c maze-node.c util.c maze-generator.c -Wall -Wpedantic -DDEBUG -fsanitize=address -U_FORTIFY_SOURCE -D_FORTIFY_SOURCE=0
# strip maze
