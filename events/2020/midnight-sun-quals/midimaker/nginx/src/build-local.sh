#!/bin/sh
if [ -z "$DEBUG" ]
then
    echo "Production build"
    CXXFLAGS=
else 
    echo "Debug build"
    CXXFLAGS=-DDEBUG
fi

nasm -f elf64 gadget.asm -o gadget.o
g++ -static $CXXFLAGS -o converter converter.cpp gadget.o -no-pie
