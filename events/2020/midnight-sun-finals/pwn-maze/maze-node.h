#define NODE_ID_LEN 16

#include "maze-generator.h"

int spawn_node(const char* node_name, const char* exe, const maze_map_node* node_data, int tunnels[][2], const size_t num_nodes, const size_t maze_width);
int exec_node(const char* node_name, const char* exe, const maze_map_node* node_data, int tunnels[][2], const size_t num_nodes, const size_t maze_width);

int get_node_name(char *node_name, size_t maxlen, const node_id_t node_id, const size_t num_nodes);

int start_node_entrance(const char* node_name, const node_id_t node_id, const node_id_t num_nodes, int tunnels[4]);
int start_node_exit(const char* node_name, const node_id_t node_id, const node_id_t num_nodes, int tunnels[4]);
int start_node(const char* node_name, const node_id_t node_id, const node_id_t num_nodes, int tunnels[4]);

int run_node(const char* node_name, const node_id_t node_id, const node_id_t num_nodes, int tunnels[4]);
//int interact_tunnel(const char *node_name, const node_id_t node_id, const node_id_t num_nodes, int fd);
