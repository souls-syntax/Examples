# BFS (Breadth First Search) Pattern Handbook

## What is BFS?

BFS explores nodes level by level.

Think:

```text
Level 0
    ↓
Level 1
    ↓
Level 2
    ↓
Level 3
```

Unlike DFS:

```text
DFS
    ↓
Go Deep First

BFS
    ↓
Visit By Levels
```

---

# Recognition

Use BFS when you see:

```text
Shortest Path

Minimum Steps

Minimum Moves

Level Order Traversal

Nearest Node

Nearest Exit

Spread Simulation
```

Keywords:

```text
Minimum

Shortest

Fewest

Nearest
```

---

# Core Idea

Use a queue.

```text
FIFO

First In
First Out
```

Visit nodes in order discovered.

---

# BFS Template

```cpp
vector<vector<int>> adj;
vector<bool> vis(n);

queue<int> q;

q.push(start);

vis[start] = true;

while (!q.empty()) {

    int node = q.front();

    q.pop();

    for (int nxt : adj[node]) {

        if (!vis[nxt]) {

            vis[nxt] = true;

            q.push(nxt);
        }
    }
}
```

---

# Why Queue?

Because BFS processes:

```text
Current Level

Before

Next Level
```

Queue naturally preserves this order.

---

# BFS Traversal Example

Graph:

```text
        1
      /   \
     2     3
    / \
   4   5
```

Starting from:

```text
1
```

Order:

```text
1

2 3

4 5
```

BFS:

```text
1 2 3 4 5
```

---

# BFS With Distance

Most common variation.

Store shortest distance from source.

```cpp
vector<int> dist(n, -1);

queue<int> q;

q.push(src);

dist[src] = 0;

while (!q.empty()) {

    int node = q.front();

    q.pop();

    for (int nxt : adj[node]) {

        if (dist[nxt] == -1) {

            dist[nxt] =
                dist[node] + 1;

            q.push(nxt);
        }
    }
}
```

---

# Why BFS Finds Shortest Path?

Because nodes are visited:

```text
Distance 0

Distance 1

Distance 2

Distance 3
```

in increasing order.

---

# Shortest Path in Unweighted Graph

Recognition:

```text
Every Edge Weight = 1

Minimum Number Of Edges

Minimum Steps
```

Use:

```text
BFS
```

---

# Multi Source BFS

Very important pattern.

Instead of:

```text
One Start Node
```

Start from:

```text
Many Start Nodes
```

---

Template

```cpp
queue<int> q;

for (all sources) {

    q.push(source);

    dist[source] = 0;
}

while (!q.empty()) {

    int node = q.front();

    q.pop();

    for (int nxt : adj[node]) {

        if (dist[nxt] == -1) {

            dist[nxt] =
                dist[node] + 1;

            q.push(nxt);
        }
    }
}
```

---

Common Problems

```text
Rotting Oranges

01 Matrix

Walls And Gates

Fire Spread
```

---

# BFS On Grid

Most common BFS variant.

---

Direction Array

```cpp
int dr[] = {-1, 1, 0, 0};

int dc[] = {0, 0, -1, 1};
```

---

Template

```cpp
queue<pair<int,int>> q;

q.push({sr, sc});

vis[sr][sc] = true;

while (!q.empty()) {

    auto [r, c] = q.front();

    q.pop();

    for (int k = 0; k < 4; k++) {

        int nr = r + dr[k];

        int nc = c + dc[k];

        if (valid &&
            !vis[nr][nc]) {

            vis[nr][nc] = true;

            q.push({nr, nc});
        }
    }
}
```

---

# Level Order Traversal

Tree BFS.

Recognition:

```text
Print Tree Level By Level
```

Template

```cpp
queue<TreeNode*> q;

q.push(root);

while (!q.empty()) {

    TreeNode* node =
        q.front();

    q.pop();

    if (node->left)
        q.push(node->left);

    if (node->right)
        q.push(node->right);
}
```

---

# Level-by-Level BFS

Used when levels matter.

Template

```cpp
while (!q.empty()) {

    int sz = q.size();

    for (int i = 0;
         i < sz;
         i++) {

        auto node = q.front();

        q.pop();

        process(node);

        ...
    }
}
```

---

Applications

```text
Tree Levels

Shortest Moves

Minimum Operations
```

---

# BFS Complexity

Adjacency List:

```text
Time:
O(V + E)

Space:
O(V)
```

---

Grid BFS:

```text
Time:
O(rows × cols)

Space:
O(rows × cols)
```

---

# BFS vs DFS

| DFS | BFS |
|------|------|
| Stack | Queue |
| Deep First | Level First |
| Good For Traversal | Good For Shortest Path |
| Recursive | Iterative |
| Less Memory | More Memory |

---

# Common Problems

### Easy

```text
Binary Tree Level Order

Flood Fill

Minimum Depth
```

---

### Medium

```text
Number Of Islands

Rotting Oranges

01 Matrix

Nearest Exit
```

---

### Hard

```text
Word Ladder

Shortest Path In Binary Matrix

Open The Lock
```

---

# Common Mistakes

## Marking Visited Too Late

Wrong:

```cpp
q.push(nxt);

vis[nxt] = true;
```

Can insert duplicates.

---

Correct:

```cpp
vis[nxt] = true;

q.push(nxt);
```

---

## Forgetting Distance Array

For shortest path problems:

```text
Need Distances
```

Not just visited.

---

## Using DFS For Shortest Path

If graph is:

```text
Unweighted
```

Use:

```text
BFS
```

Not DFS.

---

## Ignoring Multi-Source BFS

Many shortest-spread problems:

```text
Start From Multiple Cells
```

Use:

```text
Multi Source BFS
```

---

# Interview Recognition Cheat Sheet

If you hear:

```text
Shortest Path
```

Think:

```text
BFS
```

(if unweighted)

---

If you hear:

```text
Minimum Moves
```

Think:

```text
BFS
```

---

If you hear:

```text
Nearest
```

Think:

```text
BFS
```

---

If you hear:

```text
Level Order
```

Think:

```text
BFS
```

---

# Quick Memory Trick

```text
Queue
    ↓
Levels
    ↓
Shortest Path
```

---

# Connection To Other Patterns

```text
BFS
    ↓
Shortest Path

BFS
    ↓
Level Order Traversal

BFS
    ↓
Multi Source BFS

BFS
    ↓
Dijkstra
```

Dijkstra is basically:

```text
BFS
+
Priority Queue
```

for weighted graphs.

---

# One-Line Summary

```text
BFS explores nodes level by level and guarantees shortest paths in unweighted graphs.
```
