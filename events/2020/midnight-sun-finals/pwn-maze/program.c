#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include <unistd.h>

#include <sys/socket.h>

#include "maze-generator.h"
#include "maze-node.h"
#include "util.h"
#include "config.h"

#define NODE_NAME_LEN 64
#define MAZE_WIDTH 4
#define MAZE_HEIGHT 4
#define NUM_NODES MAZE_WIDTH*MAZE_HEIGHT

int init(void) {
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);

    FILE *random = fopen("/dev/urandom", "r");
    unsigned int rand_seed;
    if(fread((void*)&rand_seed, sizeof(unsigned int), 1, random) != 1) {
        fprintf(stderr, "Failed to initialize random, exiting.\n");
        exit(1);
    }
    fclose(random);
    srand(rand_seed);
    return 0;
}

int init_tunnels(const size_t num_tunnels, int tunnels[][2]) {

    DEBUG_PRINT("[Init] Creating %d fds\n", 2*num_tunnels);

    for(size_t i = 0; i < num_tunnels; i++) {
        socketpair(PF_LOCAL, SOCK_STREAM, 0, tunnels[i]);
    }
    
    return 0;
}

int main(int argc, const char **argv, const char **envp) {
    init();

    const char* exe_name = argv[0];
    if(argc == 1) {

        const size_t num_tunnels = MAZE_HEIGHT*(MAZE_WIDTH-1) + (MAZE_HEIGHT-1)*MAZE_WIDTH;
        int tunnels[num_tunnels][2];
        init_tunnels(num_tunnels, tunnels);

        maze_map_node maze[NUM_NODES];
        
        generate_maze(NUM_NODES, MAZE_WIDTH, maze);

        const char *node_name = "maze";
        DEBUG_PRINT("[%s] Creating nodes\n", node_name);
        for(int i = 1; i < NUM_NODES; i++) {
            spawn_node(node_name, exe_name, &maze[i], tunnels, NUM_NODES, MAZE_WIDTH);
        }
        exec_node(node_name, exe_name, &maze[0], tunnels, NUM_NODES, MAZE_WIDTH);

    } else if(argc == 4) {
        const node_id_t node_id = atoi(argv[1]);
        const node_id_t num_nodes = atoi(argv[2]);
        const char* fd_keep_str = argv[3];
        int fd_tunnels[4];
        sscanf(fd_keep_str, "%d,%d,%d,%d", &fd_tunnels[0], &fd_tunnels[1], &fd_tunnels[2], &fd_tunnels[3]);

        if(node_id == 0) {
            fprintf(stderr, "[???] Invalid node ID: \"%s\". Exiting\n", argv[1]);
            return -1;
        }
        char node_name[NODE_NAME_LEN];
        get_node_name(node_name, NODE_NAME_LEN, node_id, num_nodes);
        DEBUG_PRINT("[%s] fds open: %d,%d,%d,%d\n", node_name, fd_tunnels[0], fd_tunnels[1], fd_tunnels[2], fd_tunnels[3]);
        for(size_t i = 0; i < 4; i++) {
            if(fd_tunnels[i] == 0) {
                fd_tunnels[i] = -1;
            }
        }

        DEBUG_PRINT("[%s] Init\n", node_name);
        DEBUG_PRINT("[%s] Canary: "CANARY_FMT"\n", node_name, read_canary());

        if(node_id == 1) {
            return start_node_entrance(node_name, node_id, num_nodes, fd_tunnels);
        } else if(node_id == NUM_NODES) {
            return start_node_exit(node_name, node_id, num_nodes, fd_tunnels);
        } else if(node_id < NUM_NODES) {
            return start_node(node_name, node_id, num_nodes, fd_tunnels);
        }
    }

    fprintf(stderr, "[???] Unknown error, exiting.\n");
    return -1;
}
