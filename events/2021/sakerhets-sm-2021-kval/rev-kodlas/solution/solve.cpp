// CI solver for rev-kodlas: simulate the keypad-lock HDL with Verilator and
// recover the unlock code without reading it. The lock FSM advances one state
// per correct keypad digit and resets to 0 on a wrong one, so at each position
// we try digits 0-9 (driven through the keypad matrix exactly as the hardware
// is scanned) and keep the one that advances the state. 15 correct digits ->
// state 15 (lock open) -> the flag SSM{<digits>}.
#include "Vkodlas.h"
#include "Vkodlas___024root.h"
#include "verilated.h"
#include <cstdio>

static void press(Vkodlas *tb, int digit) {
    tb->RST = 1; // active-low reset: 1 = run
    for (int i = 0; i < 20; i++) {
        tb->COL_1 = tb->COL_2 = tb->COL_3 = 0; // avoid residual column from the previous digit
        switch (digit) {
            case 0: tb->COL_2 = tb->ROW_D ? 1 : 0; break;
            case 1: tb->COL_1 = tb->ROW_A ? 1 : 0; break;
            case 2: tb->COL_2 = tb->ROW_A ? 1 : 0; break;
            case 3: tb->COL_3 = tb->ROW_A ? 1 : 0; break;
            case 4: tb->COL_1 = tb->ROW_B ? 1 : 0; break;
            case 5: tb->COL_2 = tb->ROW_B ? 1 : 0; break;
            case 6: tb->COL_3 = tb->ROW_B ? 1 : 0; break;
            case 7: tb->COL_1 = tb->ROW_C ? 1 : 0; break;
            case 8: tb->COL_2 = tb->ROW_C ? 1 : 0; break;
            case 9: tb->COL_3 = tb->ROW_C ? 1 : 0; break;
        }
        tb->CLK = 1 - tb->CLK;
        tb->eval();
    }
}

static int run(const int *code, int n) {
    Vkodlas *tb = new Vkodlas;
    tb->COL_1 = tb->COL_2 = tb->COL_3 = 0;
    tb->CLK = 0; tb->RST = 0; tb->eval();   // assert reset
    tb->CLK = 1; tb->RST = 0; tb->eval();
    for (int k = 0; k < n; k++) press(tb, code[k]);
    int st = tb->rootp->kodlas__DOT__lock_a__DOT__state;
    delete tb;
    return st;
}

int main(int argc, char **argv) {
    Verilated::commandArgs(argc, argv);
    int code[15];
    for (int pos = 0; pos < 15; pos++) {
        code[pos] = -1;
        for (int d = 0; d < 10; d++) {
            code[pos] = d;
            if (run(code, pos + 1) == pos + 1) break;
        }
    }
    printf("SSM{");
    for (int i = 0; i < 15; i++) printf("%d", code[i]);
    printf("}\n");
    return 0;
}
