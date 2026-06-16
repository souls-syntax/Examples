# Lowest Common Ancestor (LCA) Pattern Handbook

## What is LCA?

The Lowest Common Ancestor of two nodes:

```text
p

and

q
```

is the deepest node that is an ancestor of both.

---

# Example

```text
        3
      /   \
     5     1
    / \   / \
   6   2 0   8
      / \
     7   4
```

---

LCA:

```text
5 and 1

=
3
```

---

LCA:

```text
7 and 4

=
2
```

---

# Recognition

Use LCA when you see:

```text
Common Ancestor

Path Between Nodes

Tree Queries

Distance Between Nodes

Kth Ancestor
```

Keywords:

```text
Ancestor

Common Parent

Deepest Common Node
```

---

# Brute Force Idea

Store:

```text
All Ancestors Of p

All Ancestors Of q
```

Find last common.

---

Complexity:

```text
O(n)
```

---

# Standard Binary Tree LCA

Most important interview solution.

---

## Core Idea

For each node:

```text
Search Left

Search Right
```

---

Cases:

```text
p found left

q found right

↓

Current node is LCA
```

---

# Template

```cpp
TreeNode* lca(
    TreeNode* root,
    TreeNode* p,
    TreeNode* q
) {

    if (!root
        || root == p
        || root == q)
        return root;

    TreeNode* left =
        lca(
            root->left,
            p,
            q
        );

    TreeNode* right =
        lca(
            root->right,
            p,
            q
        );

    if (left && right)
        return root;

    return left
           ? left
           : right;
}
```

---

# Why Does It Work?

Case 1:

```text
p in left subtree

q in right subtree
```

Current node:

```text
Lowest Common Ancestor
```

---

Case 2:

```text
Both in left subtree
```

Answer exists left.

---

Case 3:

```text
Both in right subtree
```

Answer exists right.

---

# Complexity

```text
Time:
O(n)

Space:
O(h)
```

where:

```text
h = height
```

---

# LCA In BST

Much easier.

Use BST property.

---

## Key Observation

If:

```text
p < root

q < root
```

go left.

---

If:

```text
p > root

q > root
```

go right.

---

Otherwise:

```text
Current Node = LCA
```

---

# Template

```cpp
TreeNode* lcaBST(
    TreeNode* root,
    TreeNode* p,
    TreeNode* q
) {

    while (root) {

        if (
            p->val < root->val
            &&
            q->val < root->val
        ) {

            root =
                root->left;
        }

        else if (
            p->val > root->val
            &&
            q->val > root->val
        ) {

            root =
                root->right;
        }

        else {

            return root;
        }
    }

    return nullptr;
}
```

---

# Complexity

Balanced BST:

```text
O(log n)
```

---

Worst Case:

```text
O(n)
```

---

# Distance Between Nodes

Common trick.

---

Formula:

```text
dist(u,v)

=

depth(u)

+

depth(v)

-

2 * depth(LCA)
```

---

# Binary Lifting LCA

Competitive programming version.

---

Recognition:

```text
Many LCA Queries

Large Tree
```

---

Idea:

```text
Store

2^k Ancestors
```

for each node.

---

Complexity:

```text
Preprocessing:
O(n log n)

Query:
O(log n)
```

---

# Common Problems

### Easy

```text
LCA Of Binary Tree

LCA Of BST
```

---

### Medium

```text
Distance Between Nodes

Kth Ancestor
```

---

### Hard

```text
Binary Lifting

Heavy Light Decomposition
```

---

# Common Mistakes

## Forgetting Base Case

Need:

```cpp
root == p

or

root == q
```

---

## Using BST Logic On Normal Tree

Only valid for:

```text
BST
```

---

## Confusing Ancestor With Parent

Ancestor:

```text
Parent

Grandparent

Great Grandparent
```

---

# Recognition Cheat Sheet

If problem says:

```text
Common Ancestor
```

Think:

```text
LCA
```

---

If problem says:

```text
Distance Between Nodes
```

Think:

```text
LCA
```

---

If problem says:

```text
Many Tree Queries
```

Think:

```text
Binary Lifting
```

---

# Quick Memory Trick

```text
One Found Left

One Found Right

↓

Current Node
=
LCA
```

---

# One-Line Summary

```text
LCA finds the deepest node that is an ancestor of two given nodes.
```

---
---
---

