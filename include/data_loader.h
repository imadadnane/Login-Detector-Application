

#ifndef DATA_LOADER_H
#define DATA_LOADER_H

#include "common_types.h"

// Function prototypes
void loadData(const char* filename);
void exportUserStats(const char* filename);
void exportGraphEdges(const char* nodesFile, const char* edgesFile);
void exportSortingPerformance(const char* filename);
void exportTreeClassification(const char* filename);
void exportAllData();

#endif // DATA_LOADER_H
