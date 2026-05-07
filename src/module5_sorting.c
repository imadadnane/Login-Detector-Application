
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include "../include/common_types.h"
#include "../include/module5_sorting.h"

void bubbleSort(UserStat stats[], int n) {
    for (int i = 0; i < n - 1; i++) {
        for (int j = 0; j < n - i - 1; j++) {
            if (stats[j].failCount < stats[j+1].failCount) {
                UserStat temp = stats[j];
                stats[j] = stats[j+1];
                stats[j+1] = temp;
            }
        }
    }
}

void insertionSort(UserStat stats[], int n) {
    for (int i = 1; i < n; i++) {
        UserStat key = stats[i];
        int j = i - 1;
        while (j >= 0 && stats[j].failCount < key.failCount) {
            stats[j + 1] = stats[j];
            j--;
        }
        stats[j + 1] = key;
    }
}

int partition(UserStat stats[], int low, int high) {
    int pivot = stats[high].failCount;
    int i = low - 1;
    for (int j = low; j < high; j++) {
        if (stats[j].failCount > pivot) {
            i++;
            UserStat temp = stats[i];
            stats[i] = stats[j];
            stats[j] = temp;
        }
    }
    UserStat temp = stats[i + 1];
    stats[i + 1] = stats[high];
    stats[high] = temp;
    return i + 1;
}

void quickSort(UserStat stats[], int low, int high) {
    if (low < high) {
        int pi = partition(stats, low, high);
        quickSort(stats, low, pi - 1);
        quickSort(stats, pi + 1, high);
    }
}

void merge(UserStat stats[], int l, int m, int r) {
    int n1 = m - l + 1;
    int n2 = r - m;
    UserStat L[n1], R[n2];
    
    for (int i = 0; i < n1; i++) L[i] = stats[l + i];
    for (int j = 0; j < n2; j++) R[j] = stats[m + 1 + j];
    
    int i = 0, j = 0, k = l;
    while (i < n1 && j < n2) {
        if (L[i].failCount >= R[j].failCount) {
            stats[k++] = L[i++];
        } else {
            stats[k++] = R[j++];
        }
    }
    while (i < n1) stats[k++] = L[i++];
    while (j < n2) stats[k++] = R[j++];
}

void mergeSort(UserStat stats[], int l, int r) {
    if (l < r) {
        int m = l + (r - l) / 2;
        mergeSort(stats, l, m);
        mergeSort(stats, m + 1, r);
        merge(stats, l, m, r);
    }
}

void module5_Sort() {
    UserStat stats[MAX_USERS];
    int userCount = 0;

    for(int i=0; i<arrayCount; i++) {
        int found = -1;
        for(int j=0; j<userCount; j++) {
            if(strcmp(stats[j].username, arrayDB[i].username) == 0) {
                found = j;
                break;
            }
        }
        
        if(found == -1) {
            strcpy(stats[userCount].username, arrayDB[i].username);
            stats[userCount].failCount = (strcmp(arrayDB[i].status, "FAILED") == 0) ? 1 : 0;
            userCount++;
        } else {
            if(strcmp(arrayDB[i].status, "FAILED") == 0)
                stats[found].failCount++;
        }
    }

    printf("\n--- SORTING ALGORITHM COMPARISON ---\n");
    
    UserStat temp[MAX_USERS];
    clock_t start, end;
    
    // Bubble Sort
    memcpy(temp, stats, sizeof(UserStat) * userCount);
    start = clock();
    bubbleSort(temp, userCount);
    end = clock();
    printf("Bubble Sort:    %.8f seconds\n", ((double)(end-start))/CLOCKS_PER_SEC);
    
    // Insertion Sort
    memcpy(temp, stats, sizeof(UserStat) * userCount);
    start = clock();
    insertionSort(temp, userCount);
    end = clock();
    printf("Insertion Sort: %.8f seconds\n", ((double)(end-start))/CLOCKS_PER_SEC);
    
    // Quick Sort
    memcpy(temp, stats, sizeof(UserStat) * userCount);
    start = clock();
    quickSort(temp, 0, userCount - 1);
    end = clock();
    printf("Quick Sort:     %.8f seconds\n", ((double)(end-start))/CLOCKS_PER_SEC);
    
    // Merge Sort
    memcpy(temp, stats, sizeof(UserStat) * userCount);
    start = clock();
    mergeSort(temp, 0, userCount - 1);
    end = clock();
    printf("Merge Sort:     %.8f seconds\n", ((double)(end-start))/CLOCKS_PER_SEC);

    printf("\n--- HIGH RISK USERS (Sorted by failures) ---\n");
    for(int i=0; i<userCount; i++) {
        printf("%d. %s : %d failures\n", i+1, temp[i].username, temp[i].failCount);
    }
}
