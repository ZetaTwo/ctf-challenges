#!/usr/bin/env python3

import base64

flag = 'midnight{you_m1gh7_want_t0_ch3ck_dat_d3compilati0n}'

print(base64.b64encode(bytes(x^0x42 for x in flag.encode('ascii'))))
