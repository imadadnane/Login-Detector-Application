
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "../include/common_types.h"
#include "../include/module1_storage.h"
#include "../include/module2_stack.h"

int getStackSize(StackNode* top) {
    int size = 0;
    StackNode* current = top;
    while (current != NULL) {
        size++;
        current = current->next;
    }
    return size;
}

void push(StackNode** top, LoginAttempt data) {
    StackNode* newNode = (StackNode*)malloc(sizeof(StackNode));
    newNode->data = data;
    newNode->next = *top;
    *top = newNode;
}

void pop(StackNode** top) {
    if (*top == NULL) return;
    StackNode* temp = *top;
    *top = (*top)->next;
    free(temp);
}

void module2_StackCheck(const char* targetUser, int k) {
    StackNode* stack = NULL;
    int maxConsecutive = 0;
    
    printf("\n========================================\n");
    printf("  SUSPICIOUS USER ANALYSIS (STACK)\n");
    printf("========================================\n");
    printf("Target User: %s\n", targetUser);
    printf("Threshold (k): %d consecutive failures\n", k);
    printf("========================================\n\n");
    
    // Traverse list to find user's actions
    Node* current = listHead;
    while (current != NULL) {
        if (strcmp(current->data.username, targetUser) == 0) {
            if (strcmp(current->data.status, "FAILED") == 0) {
                // Push failed attempt to stack
                push(&stack, current->data);
                
                // Get current stack size (this IS the consecutive failure count)
                int currentSize = getStackSize(stack);
                
                printf("⚠️  [FAILED] Time=%d, IP=%s\n", 
                       current->data.timestamp, current->data.ip_address);
                printf("   📚 Stack Size: %d failure(s) in streak\n\n", currentSize);
                
                // Update max consecutive failures based on STACK SIZE
                if (currentSize > maxConsecutive) {
                    maxConsecutive = currentSize;
                }
            } else {
                // Success breaks the consecutive failure streak
                int stackSizeBeforeClear = getStackSize(stack);
                
                printf("✅ [SUCCESS] Time=%d, IP=%s\n", 
                       current->data.timestamp, current->data.ip_address);
                
                if (stackSizeBeforeClear > 0) {
                    printf("   🧹 Clearing stack (%d failure(s) removed)\n\n", 
                           stackSizeBeforeClear);
                    
                    // Pop all failures from stack (reset streak)
                    while(stack != NULL) {
                        pop(&stack);
                    }
                } else {
                    printf("   Stack was already empty\n\n");
                }
            }
        }
        current = current->next;
    }
    
    printf("========================================\n");
    printf("         ANALYSIS RESULT\n");
    printf("========================================\n");
    printf("Maximum consecutive failures: %d\n", maxConsecutive);
    printf("Detection threshold: %d\n", k);
    printf("----------------------------------------\n");
    
    if (maxConsecutive >= k) {
        printf("🚨 STATUS: SUSPICIOUS USER DETECTED!\n");
        printf("   User '%s' had %d consecutive failures\n", targetUser, maxConsecutive);
        printf("   This exceeds the threshold of %d\n", k);
        printf("   RECOMMENDATION: Block or monitor closely\n");
    } else {
        printf("✅ STATUS: Normal Activity\n");
        printf("   User '%s' had max %d consecutive failures\n", targetUser, maxConsecutive);
        printf("   This is below the threshold of %d\n", k);
        printf("   RECOMMENDATION: No action needed\n");
    }
    
    // Display remaining stack contents 
    int finalStackSize = getStackSize(stack);
    if (finalStackSize > 0) {
        printf("\n⚠️  ACTIVE FAILURE STREAK:\n");
        printf("   Current stack contains %d unresolved failure(s):\n", finalStackSize);
        
        StackNode* temp = stack;
        int position = 1;
        while (temp != NULL) {
            printf("   %d. Time=%d, IP=%s\n", position++, 
                   temp->data.timestamp, temp->data.ip_address);
            temp = temp->next;
        }
    } else {
        printf("\n✅ No active failure streak (stack is empty)\n");
    }
    
    printf("========================================\n");
    
    // Cleanup
    while(stack != NULL) {
        pop(&stack);
    }
}
