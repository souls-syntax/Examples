# DFS (Depth First Search) Pattern Handbook

## What is DFS?

DFS explores as deep as possible before backtracking.

Think:

```text
Go Deep
    ↓
Hit End
    ↓
Come Back
```

---

## Recognition

Use DFS when you see:

```text
Graph Traversal

Tree Traversal

Connected Components

Islands

Cycle Detection

Path Existence

Reachability

Maze Exploration
```

Keywords:

```text
Visit Everything

Explore All Paths

Connected Regions
```

---

# Core Idea

Visit node.

Explore all neighbors.

```text
Node
 ↓
Neighbor
 ↓
Neighbor's Neighbor
 ↓
...
```

---

# Recursive DFS Template

```cpp
vector<vector<int>> adj;
vector<bool> vis;

void dfs(int node) {

    vis[node] = true;

    for (int nxt : adj[node]) {

        if (!vis[nxt]) {

            dfs(nxt);
        }
    }
}
```

---

# Iterative DFS Template

Uses stack.

```cpp
stack<int> st;

st.push(start);

while (!st.empty()) {

    int node = st.top();

    st.pop();

    if (vis[node])
        continue;

    vis[node] = true;

    for (int nxt : adj[node]) {

        if (!vis[nxt]) {

            st.push(nxt);
        }
    }
}
```

---

# Graph Representation

Usually:

```cpp
vector<vector<int>> adj(n);
```

Example:

```text
1 -- 2
|
3
```

Adjacency List:

```text
1 -> 2,3
2 -> 1
3 -> 1
```

---

# Connected Components

Recognition:

```text
How Many Separate Groups?
```

Template:

```cpp
int components = 0;

for (int i = 0; i < n; i++) {

    if (!vis[i]) {

        dfs(i);

        components++;
    }
}
```

---

Complexity:

```text
O(V + E)
```

---

# DFS on Grid

Very common.

Examples:

```text
Number of Islands

Flood Fill

Surrounded Regions

Word Search
```

---

Template

```cpp
void dfs(int r, int c) {

    if (invalid)
        return;

    vis[r][c] = true;

    for (auto dir : dirs) {

        dfs(
            r + dir[0],
            c + dir[1]
        );
    }
}
```

---

# Direction Array

4-direction movement.

```cpp
int dr[] = {-1, 1, 0, 0};
int dc[] = {0, 0, -1, 1};
```

---

8-direction movement.

```cpp
int dr[] =
{-1,-1,-1,0,0,1,1,1};

int dc[] =
{-1,0,1,-1,1,-1,0,1};
```

---

# DFS on Tree

Trees are graphs.

Difference:

```text
No Cycles
```

Template:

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

# Tree Traversals

DFS naturally gives:

---

## Preorder

```text
Node
Left
Right
```

Template:

```cpp
visit(node);

dfs(left);

dfs(right);
```

---

## Inorder

```text
Left
Node
Right
```

Template:

```cpp
dfs(left);

visit(node);

dfs(right);
```

---

## Postorder

```text
Left
Right
Node
```

Template:

```cpp
dfs(left);

dfs(right);

visit(node);
```

---

# Path Existence

Recognition:

```text
Can I Reach X?
```

Template:

```cpp
bool dfs(int node) {

    if (node == target)
        return true;

    vis[node] = true;

    for (int nxt : adj[node]) {

        if (!vis[nxt]) {

            if (dfs(nxt))
                return true;
        }
    }

    return false;
}
```

---

# Cycle Detection (Undirected)

Recognition:

```text
Does Graph Contain Cycle?
```

Template:

```cpp
bool dfs(
    int node,
    int parent
) {

    vis[node] = true;

    for (int nxt :
         adj[node]) {

        if (!vis[nxt]) {

            if (dfs(nxt, node))
                return true;
        }

        else if (nxt != parent)
            return true;
    }

    return false;
}
```

---

# Topological Sort DFS Idea

Used on:

```text
DAG
```

Rule:

```text
Process Children First

Push Current Later
```

Template:

```cpp
dfs(node);

answer.push_back(node);
```

Reverse answer at end.

---

# Complexity

Adjacency List:

```text
Time:
O(V + E)

Space:
O(V)
```

---

Grid DFS:

```text
Time:
O(rows × cols)

Space:
O(rows × cols)
```

---

# DFS vs BFS

| DFS | BFS |
|------|------|
| Stack | Queue |
| Deep First | Level First |
| Less Memory | More Memory |
| Recursion Friendly | Queue Friendly |
| Good For Components | Good For Shortest Path |

---

# Common Problems

### Easy

```text
Flood Fill

Max Depth of Tree

Invert Binary Tree
```

---

### Medium

```text
Number of Islands

Clone Graph

Course Schedule
```

---

### Hard

```text
Word Search

Tree DP

Topological Sort

Strongly Connected Components
```

---

# Common Mistakes

## Forgetting Visited

```cpp
dfs(node);
```

without:

```cpp
vis[node] = true;
```

causes infinite traversal.

---

## Marking Too Late

Correct:

```cpp
vis[node] = true;
```

before exploring neighbors.

---

## Parent Check Missing

For trees:

```cpp
if (child == parent)
    continue;
```

---

## Stack Overflow

Large recursion depth:

```text
1e5+
```

Use iterative DFS.

---

# Interview Recognition Cheat Sheet

If you hear:

```text
Explore Everything
```

Think:

```text
DFS
```

---

If you hear:

```text
Connected Components
```

Think:

```text
DFS/BFS
```

---

If you hear:

```text
Tree Traversal
```

Think:

```text
DFS
```

---

If you hear:

```text
Reachability
```

Think:

```text
DFS
```

---

# Quick Memory Trick

```text
Visit

Go Deep

Backtrack
```

---

# Connection To Other Patterns

```text
Recursion
    ↓
DFS

DFS
    ↓
Backtracking

DFS
    ↓
Tree Traversal

DFS
    ↓
Cycle Detection

DFS
    ↓
Topological Sort
```

---

# One-Line Summary

```text
DFS explores a graph or tree by going as deep as possible before backtracking.
```
