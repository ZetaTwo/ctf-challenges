#!/usr/bin/env python3

import random
import sys

if len(sys.argv) != 2:
    print("Usage: %s <flag>" % sys.argv[0])
    sys.exit(1)

FLAG = sys.argv[1]

key = [random.randint(0,255) for _ in range(len(FLAG))]
key_encoded = ['\\x%02x' % x for x in key]
indices = list(range(len(FLAG)))
random.shuffle(indices)
key_shuffled = [key[x] for x in indices]
target_hash = [ord(x[0])^x[1] for x in zip(FLAG, key_shuffled)]
target_hash_encoded = ['\\x%02x' % x for x in target_hash]

verify_hash = [ord(FLAG[i])^key[indices[i]] for i in range(len(FLAG))]
assert(verify_hash == target_hash)

print("""
#include <stdio.h>
static const unsigned char key[] = "%s";

int check_flag(char* flag) {
    int fail = 0;
""" % ''.join(key_encoded))

for i in range(len(FLAG)):
    print('fail |= flag[%d]^key[%d]^%s;' % (i, indices[i], '%#04x' % target_hash[i]))
    #print('printf("Fail: %d\\n", fail);') # Debug

print("""
    if(fail == 0) {
        printf("Ok!\\n");
            return 0;
    } else {
        printf("Fail!\\n");
            return 1;
    }
}
""")