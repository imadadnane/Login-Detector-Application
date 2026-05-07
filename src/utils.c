
#include <stdio.h>
#include <stdlib.h>
#include "../include/common_types.h"
#include "../include/module1_storage.h"
#include "../include/utils.h"

// CLEANUP (Memory Management)
void cleanup() {
    Node* current = listHead;
    while (current != NULL) {
        Node* temp = current;
        current = current->next;
        free(temp);
    }
    listHead = listTail = NULL;
    printf("Memory cleaned successfully.\n");
}
