

#ifndef MODULE3_QUEUE_H
#define MODULE3_QUEUE_H

#include "common_types.h"

// --- MODULE 3: QUEUE 
typedef struct QueueNode {
    LoginAttempt data;
    struct QueueNode* next;
} QueueNode;

typedef struct {
    QueueNode *front, *rear;
} Queue;

// --- MODULE 3: PRIORITY QUEUE ---
typedef struct PriorityQueueNode {
    LoginAttempt data;
    int priority;
    struct PriorityQueueNode* next;
} PQNode;

// Function prototypes
void enqueue(Queue* q, LoginAttempt data);
LoginAttempt dequeue(Queue* q);
void enqueuePriority(PQNode** head, LoginAttempt data, int priority);
void module3_QueueSimulation();
void module3_PriorityQueue();

#endif // MODULE3_QUEUE_H
