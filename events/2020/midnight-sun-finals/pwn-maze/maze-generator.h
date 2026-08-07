#pragma once

#include <stdint.h>
#include <stddef.h>

typedef unsigned int node_id_t;

typedef struct {
    node_id_t index;
    int32_t left;
    int32_t top;
    int32_t right;
    int32_t bottom;
    int8_t visited;
    
} maze_map_node;

int generate_maze(size_t num_nodes, size_t maze_width, maze_map_node* nodes);
