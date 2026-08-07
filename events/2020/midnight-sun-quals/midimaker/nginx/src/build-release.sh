#!/bin/sh
if [ -z "$DEBUG" ]
then
    echo "Production build"
    CXXFLAGS=
else 
    echo "Debug build"
    CXXFLAGS=-DDEBUG
fi

cd /var/build/

nasm -f elf64 gadget.asm -o gadget.o
g++ -static $CXXFLAGS -o converter converter.cpp gadget.o -no-pie

mv converter /var/files/binaries/converter.bin
rm converter.cpp
