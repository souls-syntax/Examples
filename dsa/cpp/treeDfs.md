# Tree DFS Patterns Handbook

## What is Tree DFS?

Tree DFS is DFS specialized for trees.

Unlike graphs:

```text
Tree

↓

No Cycles
```

So traversal is simpler.

---

# Why Tree DFS Matters

Tree DFS is the foundation for:

```text
Subtree Problems

Path Problems

Diameter

LCA

Tree DP

Heavy-Light Decomposition
```

---

# Generic Tree DFS Template

Using adjacency list:

```cpp
void dfs(
    int node,
    int parent
) {

    for (int child :
         adj[node]) {

        if (child == parent)
            continue;

        dfs(
            child,
            node
        );
    }
}
```

---

# Why Parent Parameter?

Tree edge:

```text
u <--> v
```

appears twice.

Without parent check:

```text
Infinite Recursion
```

---

Example:

```cpp
if (child == parent)
    continue;
```

---

# Pattern 1: Subtree Size

Recognition:

```text
How Many Nodes

In Subtree?
```

---

State:

```cpp
subtree[node]
```

---

Template

```cpp
void dfs(
    int node,
    int parent
) {

    subtree[node] = 1;

    for (int child :
         adj[node]) {

        if (child == parent)
            continue;

        dfs(child, node);

        subtree[node] +=
            subtree[child];
    }
}
```

---

Meaning:

```text
Current Node

+

All Descendants
```

---

Complexity

```text
O(n)
```

---

# Pattern 2: Tree Height

Recognition:

```text
Maximum Depth

Height Of Tree
```

---

Template

```cpp
int dfs(
    int node,
    int parent
) {

    int height = 0;

    for (int child :
         adj[node]) {

        if (child == parent)
            continue;

        height =
            max(
                height,
                dfs(
                    child,
                    node
                )
            );
    }

    return height + 1;
}
```

---

# Pattern 3: Depth Of Every Node

Recognition:

```text
Distance From Root
```

---

State:

```cpp
depth[node]
```

---

Template

```cpp
void dfs(
    int node,
    int parent
) {

    for (int child :
         adj[node]) {

        if (child == parent)
            continue;

        depth[child] =
            depth[node] + 1;

        dfs(
            child,
            node
        );
    }
}
```

---

# Pattern 4: Parent Array

Recognition:

```text
Store Tree Structure

Ancestor Queries
```

---

Template

```cpp
void dfs(
    int node,
    int parent
) {

    par[node] = parent;

    for (int child :
         adj[node]) {

        if (child == parent)
            continue;

        dfs(
            child,
            node
        );
    }
}
```

---

# Pattern 5: Root-To-Node Path

Recognition:

```text
Print Path

Store Current Path
```

---

Template

```cpp
vector<int> path;

void dfs(
    int node,
    int parent
) {

    path.push_back(node);

    process(path);

    for (int child :
         adj[node]) {

        if (child == parent)
            continue;

        dfs(
            child,
            node
        );
    }

    path.pop_back();
}
```

---

# Pattern 6: Tree Diameter

Most Important Tree DFS Problem.

---

Definition

```text
Longest Path

Between Any Two Nodes
```

---

Example

```text
1
|
2
|
3
|
4
```

Diameter:

```text
3 edges
```

---

# Two DFS Method

Step 1:

```text
DFS From Any Node

↓

Find Farthest Node A
```

---

Step 2:

```text
DFS From A

↓

Find Farthest Node B
```

---

Distance:

```text
A → B
```

is diameter.

---

Complexity

```text
O(n)
```

---

# Single DFS Diameter

Interview favorite.

---

Idea

For every node:

```text
Best Height Left

+

Best Height Right
```

---

Template

```cpp
int diameter = 0;

int dfs(
    TreeNode* root
) {

    if (!root)
        return 0;

    int left =
        dfs(root->left);

    int right =
        dfs(root->right);

    diameter =
        max(
            diameter,
            left + right
        );

    return 1 +
        max(left, right);
}
```

---

Complexity

```text
O(n)
```

---

# Pattern 7: Sum Of Subtree

Recognition:

```text
Subtree Sum

Aggregate Values
```

---

State:

```cpp
sum[node]
```

---

Template

```cpp
void dfs(
    int node,
    int parent
) {

    sum[node] =
        value[node];

    for (int child :
         adj[node]) {

        if (child == parent)
            continue;

        dfs(
            child,
            node
        );

        sum[node] +=
            sum[child];
    }
}
```

---

# Pattern 8: Euler Tour

Very important for advanced trees.

---

Idea

Store:

```text
Entry Time

Exit Time
```

for every node.

---

Template

```cpp
timer++;

tin[node] = timer;

...

tout[node] = timer;
```

---

Applications:

```text
Subtree Queries

LCA

Segment Tree On Trees
```

---

# Pattern 9: Binary Lifting Prep

Store:

```text
2^k Ancestors
```

---

Used for:

```text
LCA

Kth Ancestor
```

---

Complexity

```text
O(log n)
```

query.

---

# Preorder DFS

Process:

```text
Before Children
```

---

Template

```cpp
process(node);

for (child)
    dfs(child);
```

---

Uses

```text
Entry Events

Path Building
```

---

# Postorder DFS

Process:

```text
After Children
```

---

Template

```cpp
for (child)
    dfs(child);

process(node);
```

---

Uses

```text
Subtree DP

Subtree Size

Subtree Sum
```

---

# Complexity

Most Tree DFS patterns:

```text
Time:
O(n)

Space:
O(h)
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

Subtree Size

Path Sum
```

---

### Medium

```text
Diameter

Subtree Sum

All Node Depths
```

---

### Hard

```text
Euler Tour

Binary Lifting

Tree DP
```

---

# Common Mistakes

## Forget Parent Check

```cpp
if (child == parent)
    continue;
```

---

## Mixing Preorder And Postorder

Need:

```text
Before Children

or

After Children
```

based on problem.

---

## Wrong Diameter Logic

Diameter:

```text
Longest Path

Not Height
```

---

## Global Variables Not Reset

Common bug in contests.

---

# Recognition Cheat Sheet

If problem says:

```text
Subtree
```

Think:

```text
Postorder DFS
```

---

If problem says:

```text
Depth
```

Think:

```text
Preorder DFS
```

---

If problem says:

```text
Longest Path
```

Think:

```text
Diameter
```

---

If problem says:

```text
Ancestor Queries
```

Think:

```text
Binary Lifting
```

---

# Quick Memory Trick

```text
Preorder
↓

Parent Before Children

Postorder
↓

Children Before Parent
```

---

# Connection To Other Patterns

```text
DFS
    ↓
Tree DFS

Tree DFS
    ↓
Diameter

Tree DFS
    ↓
Subtree Size

Tree DFS
    ↓
Euler Tour

Tree DFS
    ↓
Tree DP
```

---

# One-Line Summary

```text
Tree DFS is the foundation for solving subtree, path, diameter, ancestor, and dynamic programming problems on trees.
```
