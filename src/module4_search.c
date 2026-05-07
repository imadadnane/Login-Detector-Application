

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include "../include/common_types.h"
#include "../include/module4_search.h"

int compareIP(const void* a, const void* b) {
    LoginAttempt* l1 = (LoginAttempt*)a;
    LoginAttempt* l2 = (LoginAttempt*)b;
    return strcmp(l1->ip_address, l2->ip_address);
}

int countOccurrencesFromBinarySearch(LoginAttempt sortedArray[], int arraySize, 
                                     const char* targetIP, int foundIndex) {
    int count = 1; 
   
    int left = foundIndex - 1;
    while (left >= 0 && strcmp(sortedArray[left].ip_address, targetIP) == 0) {
        count++;
        left--;
    }
   
    int right = foundIndex + 1;
    while (right < arraySize && strcmp(sortedArray[right].ip_address, targetIP) == 0) {
        count++;
        right++;
    }
   
    return count;
}

void module4_Search(const char* targetIP) {
    printf("\n========================================\n");
    printf("   IP BLACKLIST SEARCH ANALYSIS\n");
    printf("========================================\n");
    printf("Target IP: %s\n", targetIP);
    printf("========================================\n\n");
    
    clock_t start, end;
    int linearFound = 0;
    int binaryFound = 0;
    
    printf("--- LINEAR SEARCH ---\n");
    printf("Method: Sequential scan through unsorted array\n");
    printf("Scanning...\n");
    
    start = clock();
    for (int i = 0; i < arrayCount; i++) {
        if (strcmp(arrayDB[i].ip_address, targetIP) == 0) {
            linearFound++;
        }
    }
    end = clock();
    double linear_time = ((double)(end - start)) / CLOCKS_PER_SEC;
    
    printf("✓ Found %d occurrence(s) of IP %s\n", linearFound, targetIP);
    printf("⏱  Time: %.8f seconds\n", linear_time);
    printf("📊 Complexity: O(n) - checks every element\n\n");

    printf("--- BINARY SEARCH (with occurrence counting) ---\n");
    printf("Method: Find first match, then scan left/right\n");
    
    // Create sorted copy
    LoginAttempt tempDB[MAX_ENTRIES];
    memcpy(tempDB, arrayDB, sizeof(LoginAttempt) * arrayCount);
    
    printf("Step 1: Sorting array...\n");
    clock_t sort_start = clock();
    qsort(tempDB, arrayCount, sizeof(LoginAttempt), compareIP);
    clock_t sort_end = clock();
    double sort_time = ((double)(sort_end - sort_start)) / CLOCKS_PER_SEC;
    printf("        Sorting completed in %.8f seconds\n", sort_time);
    
    printf("Step 2: Binary search for first occurrence...\n");
    start = clock();
    
    LoginAttempt key;
    strcpy(key.ip_address, targetIP);
    LoginAttempt* result = (LoginAttempt*)bsearch(&key, tempDB, arrayCount, 
                                                   sizeof(LoginAttempt), compareIP);
    
    if (result != NULL) {
        int foundIndex = result - tempDB;
        
        printf("        ✓ First match found at index %d\n", foundIndex);
        printf("Step 3: Counting all occurrences (scan left & right)...\n");
        
        binaryFound = countOccurrencesFromBinarySearch(tempDB, arrayCount, 
                                                       targetIP, foundIndex);
        
        printf("        ✓ Total occurrences: %d\n", binaryFound);
    } else {
        printf("        ✗ IP not found\n");
        binaryFound = 0;
    }
    
    end = clock();
    double binary_time = ((double)(end - start)) / CLOCKS_PER_SEC;
    double total_binary_time = sort_time + binary_time;
    
    printf("⏱  Search time: %.8f seconds\n", binary_time);
    printf("⏱  Total time (sort + search): %.8f seconds\n", total_binary_time);
    printf("📊 Complexity: O(log n) search + O(k) counting (k = matches)\n\n");
    
    printf("========================================\n");
    printf("   RESULTS VERIFICATION\n");
    printf("========================================\n");
    
    if (linearFound == binaryFound) {
        printf("✅ MATCH: Both methods found %d occurrence(s)\n", linearFound);
    } else {
        printf("❌ MISMATCH: Linear=%d, Binary=%d\n", linearFound, binaryFound);
    }
    
    printf("\n========================================\n");
    printf("   PERFORMANCE COMPARISON\n");
    printf("========================================\n");
    
    printf("Linear Search:       %.8f seconds\n", linear_time);
    printf("Binary Search:       %.8f seconds (search only)\n", binary_time);
    printf("Binary (with sort):  %.8f seconds (sort + search)\n", total_binary_time);
    printf("----------------------------------------\n");
    
    // Analysis
    if (total_binary_time < linear_time) {
        printf("🏆 WINNER: Binary Search (with sorting)\n");
        printf("   %.2fx faster than linear search\n", linear_time / total_binary_time);
        printf("   Note: For one-time searches, sorting overhead matters\n");
    } else {
        printf("🏆 WINNER: Linear Search\n");
        printf("   %.2fx faster than binary search with sorting\n", 
               total_binary_time / linear_time);
        printf("   Reason: Dataset too small, sorting overhead dominates\n");
    }
    

    printf("\n📊 DETAILED ANALYSIS:\n");
    printf("   • Dataset size: %d records\n", arrayCount);
    printf("   • Matches found: %d (%.1f%% of dataset)\n", 
           linearFound, (linearFound * 100.0) / arrayCount);
    
    if (binary_time < linear_time) {
        printf("   • Binary search alone: %.2fx faster\n", linear_time / binary_time);
    }
    
    printf("   • For repeated searches on same data: Binary is better\n");
    printf("   • For one-time searches: Linear might be sufficient\n");
    printf("   • Binary advantage grows with larger datasets\n");
    
    // Display found records
    if (linearFound > 0) {
        printf("\n========================================\n");
        printf("   DETAILED RECORDS FOR %s\n", targetIP);
        printf("========================================\n");
        printf("%-12s %-15s %-10s\n", "Timestamp", "Username", "Status");
        printf("----------------------------------------\n");
        
        int displayCount = 0;
        for (int i = 0; i < arrayCount && displayCount < linearFound; i++) {
            if (strcmp(arrayDB[i].ip_address, targetIP) == 0) {
                printf("%-12d %-15s %-10s\n", 
                       arrayDB[i].timestamp, 
                       arrayDB[i].username, 
                       arrayDB[i].status);
                displayCount++;
            }
        }
        
        // Risk assessment
        int failedCount = 0;
        for (int i = 0; i < arrayCount; i++) {
            if (strcmp(arrayDB[i].ip_address, targetIP) == 0 && 
                strcmp(arrayDB[i].status, "FAILED") == 0) {
                failedCount++;
            }
        }
        
        printf("\n🔍 RISK ASSESSMENT:\n");
        printf("   Total attempts: %d\n", linearFound);
        printf("   Failed attempts: %d\n", failedCount);
        printf("   Success rate: %.1f%%\n", 
               ((linearFound - failedCount) * 100.0) / linearFound);
        
        if (failedCount > 5) {
            printf("   ⚠️  RISK LEVEL: HIGH (Possible brute force attack)\n");
            printf("   RECOMMENDATION: Block this IP immediately\n");
        } else if (failedCount > 2) {
            printf("   ⚠️  RISK LEVEL: MODERATE\n");
            printf("   RECOMMENDATION: Monitor this IP closely\n");
        } else {
            printf("   ✅ RISK LEVEL: LOW\n");
            printf("   RECOMMENDATION: Normal activity\n");
        }
    } else {
        printf("\n✅ IP %s not found in logs (Clean record)\n", targetIP);
    }
    
    printf("========================================\n");
}
