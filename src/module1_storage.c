

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include "../include/common_types.h"
#include "../include/module1_storage.h"

Node* createNode(LoginAttempt data) {
    Node* newNode = (Node*)malloc(sizeof(Node));
    newNode->data = data;
    newNode->next = NULL;
    return newNode;
}

void displayData() {
    if (arrayCount == 0) {
        printf("No data loaded.\n");
        return;
    }
    
    printf("\n--- LOG DATA ---\n");
    printf("%-10s %-15s %-10s %-15s\n", "Time", "User", "Status", "IP");
    for (int i = 0; i < arrayCount; i++) {
        printf("%-10d %-15s %-10s %-15s\n", 
            arrayDB[i].timestamp, arrayDB[i].username, arrayDB[i].status, arrayDB[i].ip_address);
    }
}

void module1_PerformanceComparison() {
    if (arrayCount == 0) {
        printf("No data to analyze.\n");
        return;
    }
    
    clock_t start, end;
    double array_time, list_time;
    volatile int sum = 0; 
    int ITERATIONS = 1000; 
    
    printf("\n--- ARRAY vs LINKED LIST PERFORMANCE ---\n");
    printf("Benchmarking (Running %d iterations)...\n", ITERATIONS);
    
    start = clock();
    for(int k = 0; k < ITERATIONS; k++) { 
        for(int i = 0; i < arrayCount; i++) {
            sum += arrayDB[i].timestamp;
        }
    }
    end = clock();
    array_time = ((double)(end - start)) / CLOCKS_PER_SEC;
    
    // Test Linked List Traversal
    start = clock();
    for(int k = 0; k < ITERATIONS; k++) { 
        Node* current = listHead;
        while(current != NULL) {
            sum += current->data.timestamp;
            current = current->next;
        }
    }
    end = clock();
    list_time = ((double)(end - start)) / CLOCKS_PER_SEC;
    
    printf("Array traversal:       %.8f seconds (Total)\n", array_time);
    printf("Linked list traversal: %.8f seconds (Total)\n", list_time);
    
    if (array_time < list_time) {
        printf("Result: Array is %.2fx faster (better cache locality)\n", 
               list_time / array_time);
    } else {
        printf("Result: Linked list is %.2fx faster\n", array_time / list_time);
    }
}