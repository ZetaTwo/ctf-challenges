#include "maze-generator.h"
#include "util.h"

#include <stdlib.h>
#include <stdio.h>

int generate_maze(size_t num_nodes, size_t maze_width, maze_map_node* nodes) {
    // Init map to not connected
    for(size_t i = 0; i < num_nodes; i++) {
        nodes[i].index = i;
        nodes[i].left = -1;
        nodes[i].top = -1;
        nodes[i].right = -1;
        nodes[i].bottom = -1;
        nodes[i].visited = 0;
    }

    if((num_nodes % maze_width) || num_nodes < 1) {
        fprintf(stderr, "Incorrect maze dimensions, exiting.\n");
        exit(1);
    }

    size_t maze_height = num_nodes / maze_width;
    size_t *stack = (size_t*)malloc(sizeof(size_t)*num_nodes);
    size_t *stack_top = stack;
    *stack_top = 0;
    stack_top++;

    while(stack_top != stack) {
        size_t current_node_idx = *--stack_top;
        DEBUG_PRINT("[Init] Exploring node %d, stack size: %d\n", current_node_idx, (stack_top-stack)/sizeof(size_t*));
        maze_map_node* current_node = &nodes[current_node_idx];
        current_node->visited = 1;
        size_t start_direction = rand() % 4;
        for(size_t cand_direction = 0; cand_direction < 4; cand_direction++) {
            size_t row = current_node_idx / maze_width;
            size_t col = current_node_idx % maze_width;
            size_t cand_node_index;
            switch((start_direction + cand_direction) % 4) {
                case 0:
                    cand_node_index = row*maze_width+col-1;
                    if(col > 0 && nodes[cand_node_index].visited == 0) {
                        *stack_top++ = current_node_idx;
                        *stack_top++ = cand_node_index;
                        nodes[current_node_idx].left = cand_node_index;
                        nodes[cand_node_index].right = current_node_idx;
                        nodes[cand_node_index].visited = 1;
                        cand_direction = 4;
                        DEBUG_PRINT("[Init] Connecting nodes %d L %d\n", current_node_idx, cand_node_index);
                    }
                break;
                case 1:
                    cand_node_index = row*maze_width+col+1;
                    if(col+1 < maze_width && nodes[cand_node_index].visited == 0) {
                        *stack_top++ = current_node_idx;
                        *stack_top++ = cand_node_index;
                        nodes[current_node_idx].right = cand_node_index;
                        nodes[cand_node_index].left = current_node_idx;
                        nodes[cand_node_index].visited = 1;
                        cand_direction = 4;
                        DEBUG_PRINT("[Init] Connecting nodes %d R %d\n", current_node_idx, cand_node_index);
                    }
                break;
                case 2:
                    cand_node_index = (row-1)*maze_width+col;
                    if(row > 0  && nodes[cand_node_index].visited == 0) {
                        *stack_top++ = current_node_idx;
                        *stack_top++ = cand_node_index;
                        nodes[current_node_idx].top = cand_node_index;
                        nodes[cand_node_index].bottom = current_node_idx;
                        nodes[cand_node_index].visited = 1;
                        cand_direction = 4;
                        DEBUG_PRINT("[Init] Connecting nodes %d U %d\n", current_node_idx, cand_node_index);
                    }
                break;
                case 3:
                    cand_node_index = (row+1)*maze_width+col;
                    if(row+1 < maze_height && nodes[cand_node_index].visited == 0) {
                        *stack_top++ = current_node_idx;
                        *stack_top++ = cand_node_index;
                        nodes[current_node_idx].bottom = cand_node_index;
                        nodes[cand_node_index].top = current_node_idx;
                        nodes[cand_node_index].visited = 1;
                        cand_direction = 4;
                        DEBUG_PRINT("[Init] Connecting nodes %d D %d\n", current_node_idx, cand_node_index);
                    }
                break;
                default:
                break;
            }
        }

        DEBUG_PRINT("[Init] Done node %d, stack size: %d\n", current_node_idx, (stack_top-stack)/sizeof(size_t*));
    }

    #ifdef DEBUG
    for(size_t col = 0; col < maze_width; col++) {
        printf("__");
    }
    printf("_\n");
    for(size_t row = 0; row < maze_height; row++) {
        printf("|");
        for(size_t col = 0; col < maze_width; col++) {
            maze_map_node* cur = &nodes[row*maze_width+col];
            if(cur->bottom != -1) {
                printf(" ");
            } else {
                printf("_");
            }
            if(cur->right != -1) {
                printf(" ");
            } else {
                printf("|");
            }
        }
        printf("\n");
    }
    #endif

    free(stack);
    return 0;
}
