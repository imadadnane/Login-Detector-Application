

#ifndef MODULE6_TREE_H
#define MODULE6_TREE_H

#include "common_types.h"

// --- TREE NODE ---
typedef struct TreeNode {
    char category[30];
    int count;
    int threshold_min;
    int threshold_max;
    struct TreeNode *left, *right;
} TreeNode;

// Function prototypes
TreeNode* createTreeNode(const char* cat);
void printTreeRecursive(TreeNode* node, int level, char* prefix);
TreeNode* classifyUser(TreeNode* root, int failCount);
void freeTree(TreeNode* root);
void module6_Tree();

#endif // MODULE6_TREE_H
