#include <stdio.h>

int check_flag(char* flag);

int main(int argc, char** argv, char** envp) {
    if(argc != 2) {
        printf("Usage: %s <flag>\n", argv[0]);
        return 1;
    }

    check_flag(argv[1]);

    return 0;
}
