#include <stdint.h>
#include <stdio.h>

#ifdef DEBUG
#define DEBUG_PRINT(fmt, ...) debug_print(fmt __VA_OPT__(,) __VA_ARGS__)
#else
#define DEBUG_PRINT(fmt, ...)
#endif

int debug_print(const char* format, ...);

#ifdef __x86_64__
#define canary_t     uint64_t
#define INSN_READ    "movq %%fs:0x28, %0;"
#define CANARY_FMT   "%lx"

#elif __i386__
#define canary_t     uint32_t
#define INSN_READ    "movl %%gs:0x14, %0;"
#define CANARY_FMT   "%x"

#elif __arm__
#define canary_t     uint32_t
#define INSN_READ    "ldr r0, =__stack_chk_guard; ldr r0, [r0]; mov %0, r0;"
#define CANARY_FMT   "%x"

#elif
#error "Unkown architechure or no architecture defined"
#endif

canary_t read_canary();
