

#ifndef MODULE2_STACK_H
#define MODULE2_STACK_H

#include "common_types.h"

// --- MODULE 2: STACK (For tracking consecutive failures) ---
typedef struct StackNode {
    LoginAttempt data;
    struct StackNode* next;
} StackNode;


int getStackSize(StackNode* top);
void push(StackNode** top, LoginAttempt data);
void pop(StackNode** top);
void module2_StackCheck(const char* targetUser, int k);

#endif // MODULE2_STACK_H
