

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "../include/common_types.h"
#include "../include/module7_graph.h"

void initGraph(Graph* g) {
    g->nodeCount = 0;
    memset(g->adjMatrix, 0, sizeof(g->adjMatrix));
}

int findOrAddNode(Graph* g, const char* id) {
    for(int i = 0; i < g->nodeCount; i++) {
        if(strcmp(g->nodes[i].identifier, id) == 0) {
            return i;
        }
    }
    if (g->nodeCount >= MAX_GRAPH_NODES) return -1;
    
    strcpy(g->nodes[g->nodeCount].identifier, id);
    g->nodes[g->nodeCount].visited = 0;
    return g->nodeCount++;
}

void DFS(Graph* g, int node) {
    printf("  -> %s\n", g->nodes[node].identifier);
    g->nodes[node].visited = 1;
    
    for(int i = 0; i < g->nodeCount; i++) {
        if(g->adjMatrix[node][i] && !g->nodes[i].visited) {
            DFS(g, i);
        }
    }
}

void BFS(Graph* g, int start) {
    int queue[MAX_GRAPH_NODES];
    int front = 0, rear = 0;
    
    queue[rear++] = start;
    g->nodes[start].visited = 1;
    
    printf("BFS Path: ");
    while(front < rear) {
        int current = queue[front++];
        printf("%s", g->nodes[current].identifier);
        if (front < rear) printf(" -> ");
        
        for(int i = 0; i < g->nodeCount; i++) {
            if(g->adjMatrix[current][i] && !g->nodes[i].visited) {
                queue[rear++] = i;
                g->nodes[i].visited = 1;
            }
        }
    }
    printf("\n");
}

void module7_Graph() {
    Graph g;
    initGraph(&g);
    
    printf("\n--- GRAPH ANALYSIS (IP -> User Edges) ---\n");
    
    // Build graph from failed logins
    for(int i = 0; i < arrayCount; i++) {
        if(strcmp(arrayDB[i].status, "FAILED") == 0) {
            int ipNode = findOrAddNode(&g, arrayDB[i].ip_address);
            int userNode = findOrAddNode(&g, arrayDB[i].username);
            if (ipNode >= 0 && userNode >= 0) {
                g.adjMatrix[ipNode][userNode] = 1;
                printf("Edge: IP[%s] --attacked--> User[%s]\n", 
                       arrayDB[i].ip_address, arrayDB[i].username);
            }
        }
    }
    
    if (g.nodeCount == 0) {
        printf("No failed login edges found.\n");
        return;
    }
    
    // DFS Traversal
    printf("\n--- DFS (Depth-First Search) ---\n");
    printf("Starting from: %s\n", g.nodes[0].identifier);
    DFS(&g, 0);
    
    // Reset visited flags
    for(int i = 0; i < g.nodeCount; i++) {
        g.nodes[i].visited = 0;
    }
    
    // BFS Traversal
    printf("\n--- BFS (Breadth-First Search) ---\n");
    BFS(&g, 0);
    
    printf("\nGraph analysis complete. Clustered edges from one IP indicate a coordinated attack.\n");
}
