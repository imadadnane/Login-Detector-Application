

#ifndef MODULE4_SEARCH_H
#define MODULE4_SEARCH_H

#include "common_types.h"

// Function prototypes
int compareIP(const void* a, const void* b);
int countOccurrencesFromBinarySearch(LoginAttempt sortedArray[], int arraySize, 
                                     const char* targetIP, int foundIndex);
void module4_Search(const char* targetIP);

#endif // MODULE4_SEARCH_H
