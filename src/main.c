/*
 * MALICIOUS LOGIN DETECTOR
 * Semester Project - Algorithms & Data Structures
 * Authors: Hamza Khchichine
            Imad Adnane
            Karima Ed dahhak
            Hadil Boutaouar
            Brahim Nakkar
            Mouad Nhiri
 * 
 * main.c - Main program
 */
#ifdef _WIN32
#include <windows.h>
#endif
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "../include/common_types.h"
#include "../include/module1_storage.h"
#include "../include/module2_stack.h"
#include "../include/module3_queue.h"
#include "../include/module4_search.h"
#include "../include/module5_sorting.h"
#include "../include/module6_tree.h"
#include "../include/module7_graph.h"
#include "../include/data_loader.h"
#include "../include/utils.h"

LoginAttempt arrayDB[MAX_ENTRIES];
int arrayCount = 0;
Node* listHead = NULL;
Node* listTail = NULL;

int main() {
    #ifdef _WIN32
    SetConsoleOutputCP(65001); 
    #endif
    int choice;
    printf("==========================================\n");
    printf("   MALICIOUS LOGIN DETECTOR SYSTEM (v1.0) \n");
    printf("==========================================\n");
    
    loadData("data.csv");

    while(1) {
        printf("\n--- MAIN MENU ---\n");
        printf("1. View All Logs (Array/Linked List)\n");
        printf("2. Performance: Array vs Linked List\n");
        printf("3. Suspicious User Check (Stack)\n");
        printf("4. Simulate Request Processing (Queue)\n");
        printf("5. Priority Queue Simulation\n");
        printf("6. Search Blacklist (Binary/Linear Search)\n");
        printf("7. Rank Risky Accounts (Sorting)\n");
        printf("8. Attack Classification (Tree)\n");
        printf("9. Attack Spread Analysis (Graph)\n");
        printf("10. Export Data for Visualization\n"); 
        printf("0. Exit\n");
        printf("Enter choice: ");
        scanf("%d", &choice);

        switch(choice) {
            case 1: displayData(); break;
            case 2: module1_PerformanceComparison(); break;
            case 3: {
                char user[50];
                int k;
                printf("Enter username to inspect: ");
                scanf("%49s", user);
                printf("Enter threshold (k) for failures: ");
                scanf("%d", &k);
                module2_StackCheck(user, k);
                break;
            }
            case 4: module3_QueueSimulation(); break;
            case 5: module3_PriorityQueue(); break;
            case 6: {
                char ip[20];
                printf("Enter IP to search in blacklist: ");
                scanf("%19s", ip);
                module4_Search(ip);
                break;
            }
            case 7: module5_Sort(); break;
            case 8: module6_Tree(); break;
            case 9: module7_Graph(); break;
            case 10: exportAllData(); break;
            case 0: 
                printf("Exiting...\n");
                cleanup();
                return 0;
            default: printf("Invalid choice.\n");
        }
    }
    return 0;
}
