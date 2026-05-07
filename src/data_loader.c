
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include "../include/common_types.h"
#include "../include/module1_storage.h"
#include "../include/module5_sorting.h"
#include "../include/module7_graph.h"
#include "../include/data_loader.h"

void loadData(const char* filename) {
    FILE* file = fopen(filename, "r");
    if (!file) {
        printf("Error: Could not open file %s\n", filename);
        return;
    }

    char line[MAX_LINE_LENGTH];
    while (fgets(line, sizeof(line), file)) {
        LoginAttempt la;
        char* token = strtok(line, ",");
        if(token) la.timestamp = atoi(token);
        
        token = strtok(NULL, ",");
        if(token) strcpy(la.username, token);
        
        token = strtok(NULL, ",");
        if(token) strcpy(la.status, token);
        
        token = strtok(NULL, ",");
        if(token) {
            token[strcspn(token, "\r\n")] = 0;
            strcpy(la.ip_address, token);
        }

       
        if (arrayCount < MAX_ENTRIES) {
            arrayDB[arrayCount++] = la;
        }

        Node* newNode = createNode(la);
        if (listHead == NULL) {
            listHead = listTail = newNode;
        } else {
            listTail->next = newNode;
            listTail = newNode;
        }
    }
    fclose(file);
    printf("Data Loaded Successfully. Total records: %d\n", arrayCount);
}

void exportUserStats(const char* filename) {
    printf("\n--- EXPORTING USER STATISTICS ---\n");
    
    UserStat stats[MAX_USERS];
    int userCount = 0;
    
    for(int i = 0; i < arrayCount; i++) {
        int found = -1;
        for(int j = 0; j < userCount; j++) {
            if(strcmp(stats[j].username, arrayDB[i].username) == 0) {
                found = j;
                break;
            }
        }
        
        if(found == -1 && userCount < MAX_USERS) {
            strcpy(stats[userCount].username, arrayDB[i].username);
            stats[userCount].failCount = (strcmp(arrayDB[i].status, "FAILED") == 0) ? 1 : 0;
            userCount++;
        } else if(found != -1) {
            if(strcmp(arrayDB[i].status, "FAILED") == 0)
                stats[found].failCount++;
        }
    }
    
    quickSort(stats, 0, userCount - 1);
    
    FILE* file = fopen(filename, "w");
    if(!file) {
        printf("Error: Could not create %s\n", filename);
        return;
    }
    
    fprintf(file, "Username,FailedAttempts,Category,Color\n");
    
    for(int i = 0; i < userCount; i++) {
        char category[20];
        char color[20];
        
        if(stats[i].failCount > 4) {
            strcpy(category, "Attack");
            strcpy(color, "Red");
        } else if(stats[i].failCount > 2) {
            strcpy(category, "Suspicious");
            strcpy(color, "Orange");
        } else {
            strcpy(category, "Normal");
            strcpy(color, "Green");
        }
        
        fprintf(file, "%s,%d,%s,%s\n", 
                stats[i].username, stats[i].failCount, category, color);
    }
    
    fclose(file);
    printf("✓ Exported to %s (%d users)\n", filename, userCount);
}

void exportGraphEdges(const char* nodesFile, const char* edgesFile) {
    printf("\n--- EXPORTING GRAPH DATA ---\n");
    
    Graph g;
    initGraph(&g);
    
    int edgeCount = 0;
    for(int i = 0; i < arrayCount; i++) {
        if(strcmp(arrayDB[i].status, "FAILED") == 0) {
            int ipNode = findOrAddNode(&g, arrayDB[i].ip_address);
            int userNode = findOrAddNode(&g, arrayDB[i].username);
            if(ipNode >= 0 && userNode >= 0) {
                g.adjMatrix[ipNode][userNode]++;
                edgeCount++;
            }
        }
    }
    
    FILE* nodeFile = fopen(nodesFile, "w");
    if(!nodeFile) {
        printf("Error: Could not create %s\n", nodesFile);
        return;
    }
    
    fprintf(nodeFile, "Id,Label,Type,Color\n");
    
    for(int i = 0; i < g.nodeCount; i++) {
        char type[20];
        char color[20];
        
        if(strstr(g.nodes[i].identifier, ".") != NULL) {
            strcpy(type, "IP");
            strcpy(color, "Blue");
        } else if(strstr(g.nodes[i].identifier, "hacker") != NULL) {
            strcpy(type, "Hacker");
            strcpy(color, "Red");
        } else if(strstr(g.nodes[i].identifier, "bot") != NULL) {
            strcpy(type, "Bot");
            strcpy(color, "Purple");
        } else if(strstr(g.nodes[i].identifier, "suspicious") != NULL) {
            strcpy(type, "Suspicious");
            strcpy(color, "Orange");
        } else {
            strcpy(type, "User");
            strcpy(color, "Green");
        }
        
        fprintf(nodeFile, "%s,%s,%s,%s\n", 
                g.nodes[i].identifier, g.nodes[i].identifier, type, color);
    }
    fclose(nodeFile);
    printf("✓ Exported nodes to %s (%d nodes)\n", nodesFile, g.nodeCount);
    
    FILE* edgeFile = fopen(edgesFile, "w");
    if(!edgeFile) {
        printf("Error: Could not create %s\n", edgesFile);
        return;
    }
    
    fprintf(edgeFile, "Source,Target,Weight,Type\n");
    
    int exportedEdges = 0;
    for(int i = 0; i < g.nodeCount; i++) {
        for(int j = 0; j < g.nodeCount; j++) {
            if(g.adjMatrix[i][j] > 0) {
                fprintf(edgeFile, "%s,%s,%d,Directed\n", 
                        g.nodes[i].identifier, 
                        g.nodes[j].identifier, 
                        g.adjMatrix[i][j]);
                exportedEdges++;
            }
        }
    }
    fclose(edgeFile);
    printf("✓ Exported edges to %s (%d edges)\n", edgesFile, exportedEdges);
}

void exportSortingPerformance(const char* filename) {
    printf("\n--- EXPORTING SORTING PERFORMANCE ---\n");
    
    UserStat stats[MAX_USERS];
    int userCount = 0;
    
    for(int i = 0; i < arrayCount; i++) {
        int found = -1;
        for(int j = 0; j < userCount; j++) {
            if(strcmp(stats[j].username, arrayDB[i].username) == 0) {
                found = j;
                break;
            }
        }
        
        if(found == -1 && userCount < MAX_USERS) {
            strcpy(stats[userCount].username, arrayDB[i].username);
            stats[userCount].failCount = (strcmp(arrayDB[i].status, "FAILED") == 0) ? 1 : 0;
            userCount++;
        } else if(found != -1) {
            if(strcmp(arrayDB[i].status, "FAILED") == 0)
                stats[found].failCount++;
        }
    }
    
    UserStat temp[MAX_USERS];
    clock_t start, end;
    double times[4];
    
    memcpy(temp, stats, sizeof(UserStat) * userCount);
    start = clock();
    bubbleSort(temp, userCount);
    end = clock();
    times[0] = ((double)(end - start)) / CLOCKS_PER_SEC;
    
    memcpy(temp, stats, sizeof(UserStat) * userCount);
    start = clock();
    insertionSort(temp, userCount);
    end = clock();
    times[1] = ((double)(end - start)) / CLOCKS_PER_SEC;
    
    memcpy(temp, stats, sizeof(UserStat) * userCount);
    start = clock();
    quickSort(temp, 0, userCount - 1);
    end = clock();
    times[2] = ((double)(end - start)) / CLOCKS_PER_SEC;
    
    memcpy(temp, stats, sizeof(UserStat) * userCount);
    start = clock();
    mergeSort(temp, 0, userCount - 1);
    end = clock();
    times[3] = ((double)(end - start)) / CLOCKS_PER_SEC;
    
    FILE* file = fopen(filename, "w");
    if(!file) {
        printf("Error: Could not create %s\n", filename);
        return;
    }
    
    fprintf(file, "Algorithm,TimeSeconds,Complexity,DataSize\n");
    fprintf(file, "Bubble Sort,%.8f,O(n²),%d\n", times[0], userCount);
    fprintf(file, "Insertion Sort,%.8f,O(n²),%d\n", times[1], userCount);
    fprintf(file, "Quick Sort,%.8f,O(n log n),%d\n", times[2], userCount);
    fprintf(file, "Merge Sort,%.8f,O(n log n),%d\n", times[3], userCount);
    
    fclose(file);
    printf("✓ Exported to %s\n", filename);
}

void exportTreeClassification(const char* filename) {
    printf("\n--- EXPORTING TREE CLASSIFICATION ---\n");
    
    int T1 = 2;
    int T2 = 4;
    
    UserStat stats[MAX_USERS];
    int userCount = 0;
    
    for(int i = 0; i < arrayCount; i++) {
        int found = -1;
        for(int j = 0; j < userCount; j++) {
            if(strcmp(stats[j].username, arrayDB[i].username) == 0) {
                found = j;
                break;
            }
        }
        
        if(found == -1 && userCount < MAX_USERS) {
            strcpy(stats[userCount].username, arrayDB[i].username);
            stats[userCount].failCount = (strcmp(arrayDB[i].status, "FAILED") == 0) ? 1 : 0;
            userCount++;
        } else if(found != -1) {
            if(strcmp(arrayDB[i].status, "FAILED") == 0)
                stats[found].failCount++;
        }
    }
    
    FILE* file = fopen(filename, "w");
    if(!file) {
        printf("Error: Could not create %s\n", filename);
        return;
    }
    
    fprintf(file, "Username,FailCount,Category,Color\n");
    
    int normalCount = 0, suspiciousCount = 0, attackCount = 0;
    
    for(int i = 0; i < userCount; i++) {
        char category[20];
        char color[20];
        
        if(stats[i].failCount <= T1) {
            strcpy(category, "Normal");
            strcpy(color, "Green");
            normalCount++;
        } else if(stats[i].failCount <= T2) {
            strcpy(category, "Suspicious");
            strcpy(color, "Orange");
            suspiciousCount++;
        } else {
            strcpy(category, "Attack");
            strcpy(color, "Red");
            attackCount++;
        }
        
        fprintf(file, "%s,%d,%s,%s\n", 
                stats[i].username, stats[i].failCount, category, color);
    }
    
    fclose(file);
    printf("✓ Exported to %s\n", filename);
    printf("  Normal: %d, Suspicious: %d, Attack: %d\n", 
           normalCount, suspiciousCount, attackCount);
}

void exportAllData() {
    printf("\n========================================\n");
    printf("   DATA EXPORT FOR VISUALIZATION\n");
    printf("========================================\n");
    
    exportUserStats("export_user_stats.csv");
    exportGraphEdges("export_graph_nodes.csv", "export_graph_edges.csv");
    exportSortingPerformance("export_sorting_performance.csv");
    exportTreeClassification("export_tree_classification.csv");
    
    printf("\n========================================\n");
    printf("   EXPORT COMPLETE!\n");
    printf("========================================\n");
    printf("Files created in project directory:\n");
    printf("  1. export_user_stats.csv\n");
    printf("  2. export_graph_nodes.csv\n");
    printf("  3. export_graph_edges.csv\n");
    printf("  4. export_sorting_performance.csv\n");
    printf("  5. export_tree_classification.csv\n");
    printf("\nUse these files with:\n");
    printf("  • Python visualization script\n");
    printf("  • Excel charts\n");
    printf("  • Gephi (for network graphs)\n");
    printf("========================================\n");
}
