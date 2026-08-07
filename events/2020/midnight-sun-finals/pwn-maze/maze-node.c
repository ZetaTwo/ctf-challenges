#define FD_SETSIZE 1024

#include <assert.h>
#include <fcntl.h>
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <sys/mman.h>
#include <sys/select.h>
#include <sys/stat.h>


#include "util.h"
#include "maze-node.h"
#include "seccomp.h"

int get_node_name(char *node_name, size_t maxlen, const node_id_t node_id, const size_t num_nodes)
{
    if (node_id == 1)
    {
        return snprintf(node_name, maxlen, "node %u/%lu (entrance)", node_id, num_nodes);
    }
    else if (node_id == num_nodes)
    {
        return snprintf(node_name, maxlen, "node %u/%lu (exit)", node_id, num_nodes);
    }
    else
    {
        return snprintf(node_name, maxlen, "node %u/%lu", node_id, num_nodes);
    }
}

int exec_node(const char *node_name, const char *exe, const maze_map_node *node_data, int tunnels[][2], const size_t num_nodes, const size_t maze_width)
{

    const size_t maze_height = num_nodes / maze_width;
    const size_t tunnels_per_row = maze_width - 1;
    const size_t tunnels_per_col = maze_height - 1;
    const size_t num_tunnels_horizontal = maze_height * tunnels_per_row;
    const size_t num_tunnels_vertical = maze_width * tunnels_per_col;
    size_t closed_fds = 0;

    int fd_keep[4] = {0, 0, 0, 0};

    if(num_nodes % maze_width != 0) {
        return -1;
    }

    // left-right
    for (size_t row = 0; row < maze_height; row++)
    {
        for (size_t col = 0; col < tunnels_per_col; col++)
        {
            size_t left_node_idx = row * maze_width + col;
            size_t right_node_idx = row * maze_width + col + 1;
            if (node_data->index == left_node_idx && node_data->right != -1)
            {
                close(tunnels[row * tunnels_per_row + col][1]);
                fd_keep[2] = tunnels[row * tunnels_per_row + col][0];
                closed_fds++;
            }
            else if (node_data->index == right_node_idx && node_data->left != -1)
            {
                close(tunnels[row * tunnels_per_row + col][0]);
                fd_keep[0] = tunnels[row * tunnels_per_row + col][1];
                closed_fds++;
            }
            else
            {
                close(tunnels[row * tunnels_per_row + col][0]);
                close(tunnels[row * tunnels_per_row + col][1]);
                closed_fds += 2;
            }
        }
    }
    // up-down
    for (size_t col = 0; col < maze_width; col++)
    {
        for (size_t row = 0; row < tunnels_per_row; row++)
        {
            size_t top_node_idx = row * maze_width + col;
            size_t bottom_node_idx = (row + 1) * maze_width + col;
            if (node_data->index == top_node_idx && node_data->bottom != -1)
            {
                close(tunnels[num_tunnels_horizontal + col * tunnels_per_col + row][1]);
                fd_keep[3] = tunnels[num_tunnels_horizontal + col * tunnels_per_col + row][0];
                closed_fds++;
            }
            else if (node_data->index == bottom_node_idx && node_data->top != -1)
            {
                close(tunnels[num_tunnels_horizontal + col * tunnels_per_col + row][0]);
                fd_keep[1] = tunnels[num_tunnels_horizontal + col * tunnels_per_col + row][1];
                closed_fds++;
            }
            else
            {
                close(tunnels[num_tunnels_horizontal + col * tunnels_per_col + row][0]);
                close(tunnels[num_tunnels_horizontal + col * tunnels_per_col + row][1]);
                closed_fds += 2;
            }
        }
    }

    size_t should_be_open = 0;
    if (node_data->left != -1)
        should_be_open++;
    if (node_data->top != -1)
        should_be_open++;
    if (node_data->right != -1)
        should_be_open++;
    if (node_data->bottom != -1)
        should_be_open++;

    if (node_data->index != 0)
    {
        close(STDIN_FILENO);
    }

    if (node_data->index != 0 && node_data->index+1 != num_nodes)
    {
        close(STDOUT_FILENO);
#ifndef DEBUG
        close(STDERR_FILENO);
#endif
    }

    DEBUG_PRINT("[%s] Closed %d, left %d, target %d fds\n", node_name, closed_fds, should_be_open, 2 * (num_tunnels_vertical + num_tunnels_horizontal));
    assert((should_be_open + closed_fds) == 2 * (num_tunnels_vertical + num_tunnels_horizontal));

    char child_name[NODE_ID_LEN];
    snprintf(child_name, NODE_ID_LEN, "%d", node_data->index + 1);
    char num_nodes_str[NODE_ID_LEN];
    snprintf(num_nodes_str, NODE_ID_LEN, "%lu", num_nodes);
    char keep_fds_str[256];
    snprintf(keep_fds_str, 16, "%d,%d,%d,%d", fd_keep[0], fd_keep[1], fd_keep[2], fd_keep[3]);

    int error = execlp(exe, exe, child_name, num_nodes_str, keep_fds_str, NULL);
    if (error)
    {
        fprintf(stderr, "[%s] exec() failed. Exiting.\n", node_name);
        exit(-1);
    }
    return -1;
}

int spawn_node(const char *node_name, const char *exe, const maze_map_node *node_data, int tunnels[][2], const size_t num_nodes, const size_t maze_width)
{
    pid_t pid = fork();
    if (pid == -1)
    {
        fprintf(stderr, "[%s] fork() failed. Exiting.\n", node_name);
        exit(-1);
    }
    else if (pid == 0)
    {
        return 0;
    }
    else
    {
        return exec_node(node_name, exe, node_data, tunnels, num_nodes, maze_width);
    }
}

int start_node_entrance(const char *node_name, const node_id_t node_id, const node_id_t num_nodes, int tunnels[4])
{
    tunnels[0] = 0;
    // TODO: seccomp filter 1 (entrance)
    printf("YOU ARE IN A MAZE OF TWISTY LITTLE SOCKETS, ALL ALIKE.\n");

    struct sock_filter filter[] = {
		/* Validate architecture. */
		VALIDATE_ARCHITECTURE,
		/* Grab the system call number. */
		EXAMINE_SYSCALL,
		/* List allowed syscalls. */
		ALLOW_SYSCALL(rt_sigreturn),
#ifdef __NR_sigreturn
		ALLOW_SYSCALL(sigreturn),
#endif
		ALLOW_SYSCALL(exit_group),
		ALLOW_SYSCALL(exit),
        ALLOW_SYSCALL(select),
		ALLOW_SYSCALL(read),
        ALLOW_SYSCALL(fstat),
        ALLOW_SYSCALL(lseek),
		ALLOW_SYSCALL(write),
        ALLOW_SYSCALL(mmap),
        ALLOW_SYSCALL(close),
		KILL_PROCESS,
	};
	struct sock_fprog prog = {
		.len = (unsigned short)(sizeof(filter)/sizeof(filter[0])),
		.filter = filter,
	};

	if (prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0)) {
		perror("prctl(NO_NEW_PRIVS)");
		exit(1);
	}
	if (prctl(PR_SET_SECCOMP, SECCOMP_MODE_FILTER, &prog)) {
		perror("prctl(SECCOMP)");
		exit(1);
	}

    return run_node(node_name, node_id, num_nodes, tunnels);
}

int start_node_exit(const char *node_name, const node_id_t node_id, const node_id_t num_nodes, int tunnels[4])
{
    struct sock_filter filter[] = {
		/* Validate architecture. */
		VALIDATE_ARCHITECTURE,
		/* Grab the system call number. */
		EXAMINE_SYSCALL,
		/* List allowed syscalls. */
		ALLOW_SYSCALL(rt_sigreturn),
#ifdef __NR_sigreturn
		ALLOW_SYSCALL(sigreturn),
#endif
		ALLOW_SYSCALL(exit_group),
		ALLOW_SYSCALL(exit),
        ALLOW_SYSCALL(select),
		ALLOW_SYSCALL(read),
        ALLOW_SYSCALL(fstat),
        ALLOW_SYSCALL(lseek),
		ALLOW_SYSCALL(write),
        ALLOW_SYSCALL(mmap),
        ALLOW_SYSCALL(open),
        ALLOW_SYSCALL(close),
		KILL_PROCESS,
	};
	struct sock_fprog prog = {
		.len = (unsigned short)(sizeof(filter)/sizeof(filter[0])),
		.filter = filter,
	};

	if (prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0)) {
		perror("prctl(NO_NEW_PRIVS)");
		exit(1);
	}
	if (prctl(PR_SET_SECCOMP, SECCOMP_MODE_FILTER, &prog)) {
		perror("prctl(SECCOMP)");
		exit(1);
	}

    return run_node(node_name, node_id, num_nodes, tunnels);
}

int start_node(const char *node_name, const node_id_t node_id, const node_id_t num_nodes, int tunnels[4])
{
    struct sock_filter filter[] = {
		/* Validate architecture. */
		VALIDATE_ARCHITECTURE,
		/* Grab the system call number. */
		EXAMINE_SYSCALL,
		/* List allowed syscalls. */
		ALLOW_SYSCALL(rt_sigreturn),
#ifdef __NR_sigreturn
		ALLOW_SYSCALL(sigreturn),
#endif
		ALLOW_SYSCALL(exit_group),
		ALLOW_SYSCALL(exit),
        ALLOW_SYSCALL(select),
        ALLOW_SYSCALL(fstat),
        ALLOW_SYSCALL(lseek),
		ALLOW_SYSCALL(read),
		ALLOW_SYSCALL(write),
        ALLOW_SYSCALL(mmap),
        ALLOW_SYSCALL(close),
		KILL_PROCESS,
	};
	struct sock_fprog prog = {
		.len = (unsigned short)(sizeof(filter)/sizeof(filter[0])),
		.filter = filter,
	};

	if (prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0)) {
		perror("prctl(NO_NEW_PRIVS)");
		exit(1);
	}
	if (prctl(PR_SET_SECCOMP, SECCOMP_MODE_FILTER, &prog)) {
		perror("prctl(SECCOMP)");
		exit(1);
	}

    return run_node(node_name, node_id, num_nodes, tunnels);
}

__attribute__((always_inline)) inline
static int interact_tunnel(const char *node_name, const node_id_t node_id, const node_id_t num_nodes, int fd) {
    int in_fd = fd;
    int out_fd = fd;
    if(out_fd == STDIN_FILENO) {
        out_fd = STDOUT_FILENO;
    }
    
    char input[512];
    memset(input, 0, 512);
    size_t num_read = read(in_fd, input, 1024);
    DEBUG_PRINT("[%s] Read %d bytes from fd %d\n", node_name, num_read, in_fd);
    const char* delim = " \n";
    char *command = strtok(input, delim);

    if(command == NULL) {
        dprintf(out_fd, "YOU FALL THROUGH A TRAP IN THE FLOOR AND DIE.\n");
        exit(1);
    } else if(strcmp(command, "HELP") == 0) {
        dprintf(out_fd, "AVAILABLE COMMANDS:\n");
        dprintf(out_fd, "GO <DIRECTION>\n");
        dprintf(out_fd, "SHOUT <MESSAGE>\n");
        dprintf(out_fd, "OPEN <CONTAINER>\n");
        dprintf(out_fd, "ESCAPE\n");
    } else if(strcmp(command, "SHOUT") == 0) {
        dprintf(out_fd, "YOU SHOUT INTO THE DARKNESS\n");
        char *scream = strtok(NULL, delim);
        if(scream != NULL) {
            dprintf(out_fd, "YOU HEAR AN ECHO\n");
            dprintf(out_fd, scream);
            dprintf(out_fd, "\n");
            dprintf(out_fd, scream);
            dprintf(out_fd, "\n");
            dprintf(out_fd, scream);
            dprintf(out_fd, "\n");
        }
        
    } else if (strcmp(command, "GO") == 0) {
        dprintf(out_fd, "IT'S PITCH BLACK. YOU CAN'T GO FURTHER.\n");
    } else if (strcmp(command, "OPEN") == 0) {
        dprintf(out_fd, "YOU FIND A CURIOUS CONTAINER AND TRY TO OPEN IT.\n");
        int flag_fd = open ("flag.txt", O_RDONLY);
        if(flag_fd < 0) {
            dprintf(out_fd, "THE CONTAINER IS FIRMLY CLOSED AND YOU ARE UNABLE TO OPEN IT.\n");
            return 0;
        }
        dprintf(out_fd, "THE LID SLOWLY OPENS AND YOU ARE BLINDED BY A BRIGHT GLOW RADIATING FROM THE INSIDE.\n");
        struct stat s;
        int status = fstat (flag_fd, & s);
        if(status < 0) {
            dprintf(out_fd, "THE SHINING LIGHT IS TOO STRONG. YOU CLOSE THE CONTAINER AGAIN.\n");
            close(flag_fd);
            return 0;
        }
        dprintf(out_fd, "YOU SEE A LARGE GOLDEN OBJECT INSIDE THE CONTAINER.\n");
        const char *mapped = (const char*)mmap (0, s.st_size, PROT_READ, MAP_PRIVATE, flag_fd, 0);
        if(mapped == MAP_FAILED) {
            dprintf(out_fd, "THE OBJECT IS TOO HEAVY TOO MOVE. YOU WILL HAVE TO LEAVE IT IN PLACE.\n");
            close(flag_fd);
            return 0;
        }
        dprintf(out_fd, "YOU REACH INTO THE CONTAINER AND LIF IT UP. IT IS THE MOST BEAUTIFUL THING YOU HAVE EVER SEEN.\n");
        dprintf(out_fd, "THERE IS AN INSCRIPTION ON THE OBJECT, IT READS: %s\n", mapped);
        munmap((void*)mapped, s.st_size);
        close(flag_fd);
    } else if (strcmp(command, "ESCAPE") == 0) {
        dprintf(out_fd, "AS YOU TRY TO EXIT THE MAZE, THE TUNNEL SUDDENLY COLLAPSES. YOU ARE TRAPPED. IT IS COMPLETELY DARK. IS THIS THE END?\n");
        close(in_fd);
        return 1;
    } else {
        dprintf(out_fd, "THE VOID STARES BACK AT YOU\n");
    }

    return 0;
}

int run_node(const char *node_name, const node_id_t node_id, const node_id_t num_nodes, int tunnels[4]) {

    int is_running = 1;
    while(is_running) {
        fd_set read_fds;
        FD_ZERO(&read_fds);
        for(size_t i = 0; i < 4; i++) {
            if(tunnels[i] != -1) {
                DEBUG_PRINT("[%s] FD_SET on fd %d\n", node_name, tunnels[i]);
                FD_SET(tunnels[i], &read_fds);
            }
        }

        int activity = select(FD_SETSIZE, &read_fds, NULL, NULL, NULL);
        DEBUG_PRINT("[%s] Activity: %d\n", node_name, activity);

        switch (activity)
        {
        case -1:
            fprintf(stderr, "select() error. Exiting.\n");
            exit(1);
            break;
        case 0:
            fprintf(stderr, "select() error. Exiting.\n");
            exit(1);
        default:
            for(size_t i = 0; i < 4; i++) {
                if(tunnels[i] != -1 && FD_ISSET(tunnels[i], &read_fds)) {
                    DEBUG_PRINT("[%s] Data available on fd %d\n", node_name, tunnels[i]);
                    if(interact_tunnel(node_name, node_id, num_nodes, tunnels[i])) {
                        is_running = 0;
                    }
                }
            }
            break;
        }
    }

    return 0;
}
