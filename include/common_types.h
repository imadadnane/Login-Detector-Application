
#ifndef COMMON_TYPES_H
#define COMMON_TYPES_H

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdbool.h>
#include <time.h>

#define MAX_LINE_LENGTH 1024
#define MAX_ENTRIES 5000
#define MAX_USERS 500
#define MAX_GRAPH_NODES 500

// --- CORE DATA STRUCTURE (The Login Attempt) ---
typedef struct {
    int timestamp;
    char username[50];
    char status[20]; // "SUCCESS" or "FAILED"
    char ip_address[20];
} LoginAttempt;

// --- USER STATISTICS ---
typedef struct {
    char username[50];
    int failCount;
} UserStat;

extern LoginAttempt arrayDB[MAX_ENTRIES]; // Module 1: Array
extern int arrayCount;

#endif 
