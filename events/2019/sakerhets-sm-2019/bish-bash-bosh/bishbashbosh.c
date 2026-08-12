#include <stdio.h>
#include <stdint.h>
#include <string.h>

#ifndef GENERATE_HASH
#include "flag.h"
#endif

uint8_t rol8(uint8_t value, unsigned int count) {
    return value << count | value >> (8 - count);
}

uint8_t ror8(uint8_t value, unsigned int count) {
    return value >> count | value << (8 - count);
}

uint8_t bongo(uint8_t x) {
    return rol8(x^(uint8_t)0x42, 6);
}

uint8_t bango(uint8_t x) {
    return ror8(bongo((10+x)^(uint8_t)0x13) ^ bongo((x|0xFF)^(uint8_t)0x37), 7);
}

uint8_t bingo(uint8_t x) {
    return rol8(bango((87+x)^(uint8_t)0x41) ^ bango((x|0xFF)^(uint8_t)0x01), 2);
}

uint8_t bosh(uint8_t x) {
    return ror8(bingo((13+x)^(uint8_t)0xBA) ^ bingo((x|0xFF)^(uint8_t)0x0F), 5);
}

uint8_t bash(uint8_t x) {
    return rol8(bosh((44+x)^(uint8_t)0xAA) ^ bosh((x|0xFF)^(uint8_t)0xF0), 4);
}

uint8_t bish(uint8_t x) {
    return ror8(bash((67+x)^(uint8_t)0xFF) ^ bash((x|0xFF)^(uint8_t)0xCC), 3);
}


int main(int argc, char** argv, char** envp) {
    if(argc != 2) {
        printf("Usage: %s <flag>\n", argv[0]);
        return 1;
    }

    for(int i = 0; i < strlen(argv[1]); i++) {
        uint8_t h = bish(argv[1][i])^bish((uint8_t)i);

        #ifdef GENERATE_HASH
        printf("\\x%02x", h);
        #else
        if(h != flag[i]) {
            printf("NO! Too much rushin' in!\n");
            return 1;
        }
        #endif
    }
    #ifndef GENERATE_HASH
    printf("YES! We are sneaky beaky like.\n");
    #endif

    return 0;
}
