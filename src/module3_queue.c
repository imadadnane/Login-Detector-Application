

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "../include/common_types.h"
#include "../include/module3_queue.h"

void enqueue(Queue* q, LoginAttempt data) {
    QueueNode* newNode = (QueueNode*)malloc(sizeof(QueueNode));
    newNode->data = data;
    newNode->next = NULL;
    if (q->rear == NULL) {
        q->front = q->rear = newNode;
        return;
    }
    q->rear->next = newNode;
    q->rear = newNode;
}

LoginAttempt dequeue(Queue* q) {
    LoginAttempt empty = {0, "", "", ""};
    if (q->front == NULL) return empty;
    
    QueueNode* temp = q->front;
    LoginAttempt data = temp->data;
    q->front = q->front->next;
    if (q->front == NULL) q->rear = NULL;
    free(temp);
    return data;
}

void module3_QueueSimulation() {
    Queue q = {NULL, NULL};
    
    // Load all data into Queue
    for(int i=0; i<arrayCount; i++) {
        enqueue(&q, arrayDB[i]);
    }
    
    printf("\n--- SIMULATING REAL-TIME TRAFFIC ---\n");
    // Process
    while(q.front != NULL) {
        LoginAttempt log = dequeue(&q);
        printf("Processing ID %d from %s...", log.timestamp, log.ip_address);
        if (strcmp(log.status, "FAILED") == 0) {
            printf(" [WARNING: Failed Login]\n");
        } else {
            printf(" [OK]\n");
        }
    }
}

void enqueuePriority(PQNode** head, LoginAttempt data, int priority) {
    PQNode* newNode = (PQNode*)malloc(sizeof(PQNode));
    newNode->data = data;
    newNode->priority = priority;
    newNode->next = NULL;
    
    if (*head == NULL || priority > (*head)->priority) {
        newNode->next = *head;
        *head = newNode;
    } else {
        PQNode* current = *head;
        while (current->next != NULL && current->next->priority >= priority) {
            current = current->next;
        }
        newNode->next = current->next;
        current->next = newNode;
    }
}

void module3_PriorityQueue() {
    PQNode* pq = NULL;
    
    printf("\n--- PRIORITY QUEUE SIMULATION ---\n");
    printf("Priority: FAILED = 10, SUCCESS = 1\n");
    
    // Enqueue with priorities
    for(int i = 0; i < arrayCount; i++) {
        int priority = (strcmp(arrayDB[i].status, "FAILED") == 0) ? 10 : 1;
        enqueuePriority(&pq, arrayDB[i], priority);
    }
    
    // Process (high priority first)
    while(pq != NULL) {
        PQNode* temp = pq;
        printf("[Priority %d] User=%s, Status=%s, IP=%s\n", 
               temp->priority, temp->data.username, 
               temp->data.status, temp->data.ip_address);
        pq = pq->next;
        free(temp);
    }
}
