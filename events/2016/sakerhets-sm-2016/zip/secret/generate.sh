#!/bin/sh

echo "fader_abraham" > flag.txt
zip temp.zip flag.txt
cat original.png temp.zip > mora.png
rm temp.zip flag.txt
mv mora.png ../static