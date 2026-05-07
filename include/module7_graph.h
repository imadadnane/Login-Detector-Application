

#ifndef MODULE7_GRAPH_H
#define MODULE7_GRAPH_H

#include "common_types.h"

// --- MODULE 7: GRAPH ---
typedef struct {
    char identifier[50];
    int visited;
} GraphNode;

typedef struct {
    int adjMatrix[MAX_GRAPH_NODES][MAX_GRAPH_NODES];
    GraphNode nodes[MAX_GRAPH_NODES];
    int nodeCount;
} Graph;

// Function prototypes
void initGraph(Graph* g);
int findOrAddNode(Graph* g, const char* id);
void DFS(Graph* g, int node);
void BFS(Graph* g, int start);
void module7_Graph();

#endif // MODULE7_GRAPH_H
