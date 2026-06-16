# Tree Traversals Pattern Handbook

## What is Tree Traversal?

Tree Traversal means:

```text
Visit Every Node

Exactly Once
```

in a specific order.

---

# Traversal Categories

```text
DFS Traversals
    ↓
    Preorder
    Inorder
    Postorder

BFS Traversal
    ↓
    Level Order
```

---

# Example Tree

```text
        1
      /   \
     2     3
    / \
   4   5
```

We'll use this tree for all examples.

---

# DFS Traversals

Depth First Search:

```text
Go Deep

Before

Moving Sideways
```

---

# 1. Preorder Traversal

Order:

```text
Root

Left

Right
```

---

Formula

```text
NLR

Node

Left

Right
```

---

Template

```cpp
void preorder(
    TreeNode* root
) {

    if (!root)
        return;

    visit(root);

    preorder(root->left);

    preorder(root->right);
}
```

---

Traversal Result

```text
1 2 4 5 3
```

---

Visualization

```text
1

↓

2

↓

4

↑

5

↑

3
```

---

Uses

```text
Copy Tree

Serialize Tree

Expression Trees
```

---

# 2. Inorder Traversal

Order:

```text
Left

Root

Right
```

---

Formula

```text
LNR

Left

Node

Right
```

---

Template

```cpp
void inorder(
    TreeNode* root
) {

    if (!root)
        return;

    inorder(root->left);

    visit(root);

    inorder(root->right);
}
```

---

Traversal Result

```text
4 2 5 1 3
```

---

Most Important Property

For BST:

```text
Inorder

=

Sorted Order
```

Interview favorite.

---

Uses

```text
BST Problems

Sorted Output

Validation
```

---

# 3. Postorder Traversal

Order:

```text
Left

Right

Root
```

---

Formula

```text
LRN

Left

Right

Node
```

---

Template

```cpp
void postorder(
    TreeNode* root
) {

    if (!root)
        return;

    postorder(root->left);

    postorder(root->right);

    visit(root);
}
```

---

Traversal Result

```text
4 5 2 3 1
```

---

Uses

```text
Delete Tree

Bottom-Up DP

Expression Evaluation
```

---

# Traversal Comparison

| Traversal | Order |
|------------|------------|
| Preorder | Root Left Right |
| Inorder | Left Root Right |
| Postorder | Left Right Root |

---

# Easy Memory Trick

```text
Pre
↓
Node First

In
↓
Node Middle

Post
↓
Node Last
```

---

# Recursive DFS Complexity

All DFS traversals:

```text
Time:
O(n)

Space:
O(h)
```

---

Where:

```text
h = height
```

---

# Iterative Preorder

Use stack.

---

Template

```cpp
stack<TreeNode*> st;

st.push(root);

while (!st.empty()) {

    TreeNode* node =
        st.top();

    st.pop();

    visit(node);

    if (node->right)
        st.push(node->right);

    if (node->left)
        st.push(node->left);
}
```

---

Why Right First?

```text
Stack = LIFO
```

Need:

```text
Root

Left

Right
```

---

# Iterative Inorder

Most common iterative traversal.

---

Template

```cpp
stack<TreeNode*> st;

TreeNode* curr = root;

while (curr || !st.empty()) {

    while (curr) {

        st.push(curr);

        curr = curr->left;
    }

    curr = st.top();

    st.pop();

    visit(curr);

    curr = curr->right;
}
```

---

# Iterative Postorder

Usually harder.

Common interview question.

---

Simple trick:

```text
Root Right Left

Reverse

↓

Left Right Root
```

---

# Level Order Traversal (BFS)

Order:

```text
Level By Level
```

---

Formula

```text
Queue
```

---

Template

```cpp
queue<TreeNode*> q;

q.push(root);

while (!q.empty()) {

    TreeNode* node =
        q.front();

    q.pop();

    visit(node);

    if (node->left)
        q.push(node->left);

    if (node->right)
        q.push(node->right);
}
```

---

Traversal Result

```text
1 2 3 4 5
```

---

# Level By Level BFS

Very common.

---

Template

```cpp
while (!q.empty()) {

    int sz = q.size();

    for (int i = 0;
         i < sz;
         i++) {

        TreeNode* node =
            q.front();

        q.pop();

        process(node);
    }
}
```

---

Uses

```text
Tree Levels

Zigzag Traversal

Right Side View
```

---

# Zigzag Traversal

Levels alternate:

```text
Left → Right

Right → Left
```

---

Recognition:

```text
Alternate Levels
```

---

# Vertical Traversal

Recognition:

```text
Columns

Horizontal Distance
```

---

Usually requires:

```text
BFS

+

Map
```

---

# Common Problems

### Easy

```text
Preorder Traversal

Inorder Traversal

Postorder Traversal

Level Order Traversal
```

---

### Medium

```text
Zigzag Traversal

Right Side View

Average Of Levels
```

---

### Hard

```text
Vertical Traversal

Boundary Traversal
```

---

# Common Mistakes

## Forgetting Null Check

Always:

```cpp
if (!root)
```

---

## Wrong Traversal Order

Remember:

```text
Pre

Node First

In

Node Middle

Post

Node Last
```

---

## Stack Push Order

For iterative preorder:

```cpp
Right

Then

Left
```

---

Otherwise traversal wrong.

---

## Using DFS Instead Of BFS

If problem says:

```text
Level
```

Think:

```text
BFS
```

---

# Recognition Cheat Sheet

If problem says:

```text
Sorted BST Output
```

Think:

```text
Inorder
```

---

If problem says:

```text
Copy Tree
```

Think:

```text
Preorder
```

---

If problem says:

```text
Delete Tree
```

Think:

```text
Postorder
```

---

If problem says:

```text
Level By Level
```

Think:

```text
BFS
```

---

# Quick Memory Trick

```text
Pre
↓

Node First

In
↓

Node Middle

Post
↓

Node Last
```

---

# Connection To Other Patterns

```text
DFS
    ↓
Preorder

DFS
    ↓
Inorder

DFS
    ↓
Postorder

BFS
    ↓
Level Order
```

---

# One-Line Summary

```text
Tree traversals define different orders for visiting every node and form the basis of almost all binary tree algorithms.
```
