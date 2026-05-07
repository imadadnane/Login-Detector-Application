

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "../include/common_types.h"
#include "../include/module6_tree.h"


TreeNode* createTreeNode(const char* cat) {
    TreeNode* n = (TreeNode*)malloc(sizeof(TreeNode));
    strcpy(n->category, cat);
    n->count = 0;
    n->threshold_min = -1;
    n->threshold_max = -1;
    n->left = n->right = NULL;
    return n;
}

void printTreeRecursive(TreeNode* node, int level, char* prefix) {
    if (node == NULL) return;
    
    for (int i = 0; i < level; i++) {
        printf("    ");
    }
    
    if (level > 0) {
        printf("%s── ", prefix);
    }
    
    // Print node info with threshold ranges
    if (node->threshold_min >= 0 || node->threshold_max >= 0) {
        printf("[%s: %d attempts] ", node->category, node->count);
        if (node->threshold_max == 999999) {
            printf("(failures > %d)\n", node->threshold_min);
        } else if (node->threshold_min == 0) {
            printf("(failures ≤ %d)\n", node->threshold_max);
        } else {
            printf("(%d < failures ≤ %d)\n", node->threshold_min, node->threshold_max);
        }
    } else {
        printf("[%s: %d attempts]\n", node->category, node->count);
    }
    
    // Recursively print children
    if (node->left != NULL) {
        printTreeRecursive(node->left, level + 1, "L");
    }
    if (node->right != NULL) {
        printTreeRecursive(node->right, level + 1, "R");
    }
}

// Classify a user based on their failure count
TreeNode* classifyUser(TreeNode* root, int failCount) {
    if (root == NULL) return NULL;
    
    // Check if current node matches
    if ((root->threshold_min < 0 || failCount > root->threshold_min) &&
        (root->threshold_max < 0 || failCount <= root->threshold_max)) {
        return root;
    }
    
    // Traverse left subtree
    TreeNode* result = classifyUser(root->left, failCount);
    if (result != NULL) return result;
    
    // Traverse right subtree
    return classifyUser(root->right, failCount);
}

void freeTree(TreeNode* root) {
    if (root != NULL) {
        freeTree(root->left);
        freeTree(root->right);
        free(root);
    }
}

void module6_Tree() {
    // Configuration thresholds
    int T1 = 2;  // Normal: failures <= 2
    int T2 = 4;  // Suspicious: 2 < failures <= 4
                 // Attack: failures > 4
    
    printf("\n========================================\n");
    printf("   ADVANCED ATTACK CLASSIFICATION TREE\n");
    printf("========================================\n");
    printf("Classification Thresholds:\n");
    printf("  - Normal:     failures ≤ %d\n", T1);
    printf("  - Suspicious: %d < failures ≤ %d\n", T1, T2);
    printf("  - Attack:     failures > %d\n", T2);
    printf("========================================\n\n");
    
    // Build 3-level classification tree
    TreeNode* root = createTreeNode("Total Attempts");
    
    // Level 1: Normal vs Risky
    root->left = createTreeNode("Normal");
    root->left->threshold_min = 0;
    root->left->threshold_max = T1;
    
    root->right = createTreeNode("Risky");
    root->right->threshold_min = T1;
    root->right->threshold_max = 999999;
    
    // Level 2: Split Risky into Suspicious and Attack
    root->right->left = createTreeNode("Suspicious");
    root->right->left->threshold_min = T1;
    root->right->left->threshold_max = T2;
    
    root->right->right = createTreeNode("Attack");
    root->right->right->threshold_min = T2;
    root->right->right->threshold_max = 999999;
    
    // Aggregate failures per user
    UserStat stats[MAX_USERS];
    int userCount = 0;
    
    for (int i = 0; i < arrayCount; i++) {
        int found = -1;
        for (int j = 0; j < userCount; j++) {
            if (strcmp(stats[j].username, arrayDB[i].username) == 0) {
                found = j;
                break;
            }
        }
        
        if (found == -1) {
            strcpy(stats[userCount].username, arrayDB[i].username);
            stats[userCount].failCount = 
                (strcmp(arrayDB[i].status, "FAILED") == 0) ? 1 : 0;
            userCount++;
        } else {
            if (strcmp(arrayDB[i].status, "FAILED") == 0) {
                stats[found].failCount++;
            }
        }
    }
    
    // Classify each user and update tree counts
    printf("USER CLASSIFICATION:\n");
    printf("%-15s %-10s %s\n", "Username", "Failures", "Classification");
    printf("------------------------------------------------\n");
    
    for (int i = 0; i < userCount; i++) {
        root->count++;  // Total attempts
        
        if (stats[i].failCount <= T1) {
            // Normal
            root->left->count++;
            printf("%-15s %-10d Normal\n", stats[i].username, stats[i].failCount);
        } else if (stats[i].failCount <= T2) {
            // Suspicious
            root->right->count++;
            root->right->left->count++;
            printf("%-15s %-10d ⚠️  Suspicious\n", stats[i].username, stats[i].failCount);
        } else {
            // Attack
            root->right->count++;
            root->right->right->count++;
            printf("%-15s %-10d 🚨 ATTACK\n", stats[i].username, stats[i].failCount);
        }
    }
    
    printf("\n========================================\n");
    printf("   CLASSIFICATION TREE STRUCTURE\n");
    printf("========================================\n\n");
    printTreeRecursive(root, 0, "");
    
    // Analysis and recommendations
    printf("\n========================================\n");
    printf("   SECURITY ANALYSIS\n");
    printf("========================================\n");
    
    float normalPercent = (root->left->count * 100.0) / root->count;
    float suspiciousPercent = (root->right->left->count * 100.0) / root->count;
    float attackPercent = (root->right->right->count * 100.0) / root->count;
    
    printf("Normal users:     %d (%.1f%%)\n", root->left->count, normalPercent);
    printf("Suspicious users: %d (%.1f%%)\n", root->right->left->count, suspiciousPercent);
    printf("Attack users:     %d (%.1f%%)\n", root->right->right->count, attackPercent);
    printf("----------------------------------------\n");
    
    // Threat level assessment
    if (attackPercent > 30) {
        printf("🚨 THREAT LEVEL: CRITICAL\n");
        printf("   More than 30%% of users show attack patterns!\n");
        printf("   RECOMMENDATION: Immediate security lockdown\n");
    } else if (attackPercent > 15 || suspiciousPercent > 40) {
        printf("⚠️  THREAT LEVEL: HIGH\n");
        printf("   Significant suspicious activity detected\n");
        printf("   RECOMMENDATION: Enhanced monitoring required\n");
    } else if (suspiciousPercent > 20) {
        printf("⚠️  THREAT LEVEL: MODERATE\n");
        printf("   Some suspicious patterns detected\n");
        printf("   RECOMMENDATION: Review suspicious accounts\n");
    } else {
        printf("✅ THREAT LEVEL: LOW\n");
        printf("   System appears relatively secure\n");
        printf("   RECOMMENDATION: Continue routine monitoring\n");
    }
    
    printf("========================================\n");
    
    if (root->right->right->count > 0) {
        printf("\n🚨 HIGH-RISK USERS (Attack Category):\n");
        for (int i = 0; i < userCount; i++) {
            if (stats[i].failCount > T2) {
                printf("   • %s (%d failures) - BLOCK IMMEDIATELY\n", 
                       stats[i].username, stats[i].failCount);
            }
        }
    }
    
    if (root->right->left->count > 0) {
        printf("\n⚠️  SUSPICIOUS USERS (Monitor Closely):\n");
        for (int i = 0; i < userCount; i++) {
            if (stats[i].failCount > T1 && stats[i].failCount <= T2) {
                printf("   • %s (%d failures) - Increase monitoring\n", 
                       stats[i].username, stats[i].failCount);
            }
        }
    }
    
    printf("\n");
    
    
    freeTree(root);
}
