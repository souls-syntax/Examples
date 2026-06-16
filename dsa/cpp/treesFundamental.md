# Trees Fundamentals Pattern Handbook

## What is a Tree?

A Tree is a special graph:

```text
Connected

Acyclic
```

Meaning:

```text
All Nodes Reachable

No Cycles
```

---

# Properties of a Tree

For:

```text
N Nodes
```

A tree always has:

```text
N - 1 Edges
```

---

Example:

```text
Nodes = 5

Edges = 4
```

Valid tree.

---

If:

```text
Edges > N - 1
```

Possible cycle.

---

If:

```text
Edges < N - 1
```

Disconnected.

---

# Basic Terminology

Example:

```text
        A
      /   \
     B     C
    / \
   D   E
```

---

## Root

Topmost node.

```text
A
```

---

## Parent

Direct predecessor.

```text
Parent(B) = A
```

---

## Child

Direct descendant.

```text
Children(A)

=
B, C
```

---

## Leaf Node

No children.

```text
D

E

C
```

---

## Internal Node

Has at least one child.

```text
A

B
```

---

## Sibling

Same parent.

```text
B and C
```

---

# Depth

Distance from root.

Example:

```text
A = 0

B = 1

D = 2
```

---

Formula:

```text
Depth(root) = 0
```

---

# Height

Longest path:

```text
Node → Leaf
```

---

Example:

```text
D = 0

B = 1

A = 2
```

---

Formula:

```text
Height(leaf) = 0
```

---

# Level

Usually:

```text
Level = Depth
```

Example:

```text
Level 0:
A

Level 1:
B C

Level 2:
D E
```

---

# Degree

Number of children.

Example:

```text
Degree(A) = 2

Degree(D) = 0
```

---

# Binary Tree

Each node has:

```text
At Most 2 Children
```

---

Example:

```text
        1
       / \
      2   3
```

---

# Full Binary Tree

Every node has:

```text
0

or

2 children
```

---

Valid:

```text
      1
     / \
    2   3
```

---

Invalid:

```text
      1
     /
    2
```

---

# Perfect Binary Tree

All levels completely filled.

Example:

```text
        1
      /   \
     2     3
    / \   / \
   4  5  6  7
```

---

Properties:

```text
Nodes

=
2^(h+1)-1
```

---

# Complete Binary Tree

All levels filled except possibly last.

Last level:

```text
Filled Left To Right
```

---

Example:

```text
      1
     / \
    2   3
   /
  4
```

Valid.

---

# Balanced Binary Tree

Height difference:

```text
≤ 1
```

for every node.

---

Good:

```text
O(log n)
```

operations.

---

# Degenerate Tree

Looks like:

```text
Linked List
```

Example:

```text
1
 \
  2
   \
    3
     \
      4
```

---

Height:

```text
O(n)
```

Bad.

---

# Binary Tree Node

Most common structure.

```cpp
struct TreeNode {

    int val;

    TreeNode* left;

    TreeNode* right;

    TreeNode(int x)
        : val(x),
          left(nullptr),
          right(nullptr)
    {}
};
```

---

# Tree Representation

## Pointer Representation

Used in:

```text
Binary Trees

BST

Interview Problems
```

---

## Adjacency List

Used in:

```text
Competitive Programming

General Trees
```

---

Template

```cpp
vector<vector<int>> adj(n);
```

---

# Why Trees Are Important

Many structures are trees:

```text
File Systems

DOM

BST

Heap

Trie

Segment Tree
```

---

# Tree Traversal Categories

Two major types:

---

## DFS Traversals

```text
Preorder

Inorder

Postorder
```

---

## BFS Traversal

```text
Level Order
```

---

# Tree DFS Template

```cpp
void dfs(
    int node,
    int parent
) {

    for (int child :
         adj[node]) {

        if (child == parent)
            continue;

        dfs(child, node);
    }
}
```

---

# Tree Height Template

Classic recursion.

```cpp
int height(
    TreeNode* root
) {

    if (!root)
        return 0;

    return 1 +
        max(
            height(root->left),
            height(root->right)
        );
}
```

---

# Count Nodes

```cpp
int countNodes(
    TreeNode* root
) {

    if (!root)
        return 0;

    return 1
        + countNodes(root->left)
        + countNodes(root->right);
}
```

---

# Complexity

For most tree traversals:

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

Balanced Tree:

```text
O(log n)
```

stack.

---

Worst Case:

```text
O(n)
```

stack.

---

# Common Problems

### Easy

```text
Maximum Depth

Invert Binary Tree

Count Nodes
```

---

### Medium

```text
Diameter

Balanced Tree

Path Sum
```

---

### Hard

```text
LCA

Tree DP

Serialize Tree
```

---

# Common Mistakes

## Forgetting Null Check

Always:

```cpp
if (!root)
```

first.

---

## Confusing Height and Depth

Depth:

```text
Root → Node
```

---

Height:

```text
Node → Leaf
```

---

## Assuming Binary Tree Is BST

Not true.

Binary Tree:

```text
Structure
```

---

BST:

```text
Ordering Property
```

---

# Interview Recognition Cheat Sheet

If problem says:

```text
Parent Child
```

Think:

```text
Tree
```

---

If problem says:

```text
Hierarchy
```

Think:

```text
Tree
```

---

If problem says:

```text
Root
```

Think:

```text
DFS/BFS
```

---

If problem says:

```text
Path Between Nodes
```

Think:

```text
Tree DFS
```

---

# Quick Memory Trick

```text
Tree

↓

Connected

↓

No Cycles

↓

N Nodes

↓

N-1 Edges
```

---

# Connection To Other Patterns

```text
Recursion
    ↓
Tree DFS

DFS
    ↓
Trees

Trees
    ↓
BST

Trees
    ↓
LCA

Trees
    ↓
Tree DP
```

---

# One-Line Summary

```text
A tree is a connected acyclic graph that models hierarchical relationships and forms the foundation of many advanced data structures.
```
