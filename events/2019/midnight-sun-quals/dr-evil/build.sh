#!/bin/sh
cd src
rm output.pcap
python3 process.py
mv output.pcap dr-evil.pcap
tar czvf drevil.tgz dr-evil.pcap
rm dr-evil.pcap
mv drevil.tgz ..
cd ..

