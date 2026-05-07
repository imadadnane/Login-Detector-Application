

#ifndef MODULE1_STORAGE_H
#define MODULE1_STORAGE_H

#include "common_types.h"

// --- MODULE 1: LINKED LIST NODE ---
typedef struct Node {
    LoginAttempt data;
    struct Node* next;
} Node;

// Global linked list pointers
extern Node* listHead;
extern Node* listTail;

// Function prototypes
Node* createNode(LoginAttempt data);
void displayData();
void module1_PerformanceComparison();

#endif // MODULE1_STORAGE_H
