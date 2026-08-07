#!/bin/sh

g++ -m32 -o essay essay.cpp $(pkg-config --cflags --libs hunspell)
