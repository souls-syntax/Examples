# Union Find (DSU) Pattern Handbook

## What is DSU?

DSU (Disjoint Set Union) is a data structure that efficiently maintains:

```text
Connected Components
```

in a graph.

Also called:

```text
Union Find

Disjoint Set Union

DSU
```

---

# Core Operations

DSU supports:

```text
Find

Union
```

---

## Find(x)

Returns:

```text
Representative

Leader

Parent
```

of the component containing x.

---

## Union(a, b)

Merges:

```text
Component A

and

Component B
```

---

# Recognition

Use DSU when you see:

```text
Connected Components

Merge Groups

Friend Circles

Network Connectivity

Cycle Detection

Kruskal MST

Dynamic Connectivity
```

Keywords:

```text
Connected

Groups

Components

Union

Merge
```

---

# Core Idea

Every component has:

```text
One Leader
```

Example:

```text
1 - 2 - 3

Leader = 1
```

All nodes eventually point to leader.

---

# DSU Structure

```cpp
vector<int> parent;
```

Initially:

```text
0 1 2 3 4
```

Every node is its own parent.

---

# Initialization

```cpp
vector<int> parent(n);

for (int i = 0; i < n; i++) {

    parent[i] = i;
}
```

---

# Find Operation

## Basic Version

```cpp
int find(int x) {

    if (parent[x] == x)
        return x;

    return find(parent[x]);
}
```

---

# Why Find?

Example:

```text
1 → 2 → 3

find(1)
```

Returns:

```text
3
```

Leader.

---

# Path Compression

Most important optimization.

---

Without compression:

```text
1 → 2 → 3 → 4 → 5
```

Long chain.

---

With compression:

```text
1
↓
5

2
↓
5

3
↓
5

4
↓
5
```

Everything points directly to leader.

---

Template

```cpp
int find(int x) {

    if (parent[x] == x)
        return x;

    return parent[x] =
           find(parent[x]);
}
```

---

# Union Operation

Basic version:

```cpp
void unite(
    int a,
    int b
) {

    int pa = find(a);

    int pb = find(b);

    if (pa != pb) {

        parent[pb] = pa;
    }
}
```

---

# Why Find First?

Need leaders.

Bad:

```cpp
parent[b] = a;
```

May attach non-leaders.

---

Correct:

```cpp
parent[pb] = pa;
```

---

# Union By Size

Second optimization.

Store:

```cpp
vector<int> size(n, 1);
```

---

Always attach:

```text
Smaller Tree

to

Larger Tree
```

---

Template

```cpp
void unite(
    int a,
    int b
) {

    int pa = find(a);

    int pb = find(b);

    if (pa == pb)
        return;

    if (size[pa] <
        size[pb]) {

        swap(pa, pb);
    }

    parent[pb] = pa;

    size[pa] += size[pb];
}
```

---

# Union By Rank

Alternative optimization.

Store:

```cpp
vector<int> rank(n);
```

Attach:

```text
Smaller Height

to

Larger Height
```

---

Used similarly to size.

---

# Time Complexity

Without optimization:

```text
O(n)
```

---

With:

```text
Path Compression

+
Union By Size/Rank
```

Complexity:

```text
O(α(n))
```

where:

```text
α(n)
```

is inverse Ackermann.

Practically:

```text
Almost O(1)
```

---

# Detect Cycle In Undirected Graph

Recognition:

```text
Graph

Need Cycle Detection
```

---

Idea

For every edge:

```text
u -- v
```

If:

```text
find(u)
==
find(v)
```

Cycle exists.

---

Template

```cpp
for (auto edge : edges) {

    int u = edge[0];
    int v = edge[1];

    if (find(u)
        == find(v)) {

        cycle_found();
    }

    unite(u, v);
}
```

---

# Count Connected Components

Recognition:

```text
How Many Groups?
```

---

Idea

Count unique leaders.

---

Template

```cpp
set<int> leaders;

for (int i = 0;
     i < n;
     i++) {

    leaders.insert(
        find(i)
    );
}

int components =
    leaders.size();
```

---

# Friend Circles

Recognition:

```text
Friend Network

Social Groups

Communities
```

---

Union all friendships.

Count leaders.

---

# Number Of Provinces

LeetCode classic.

Recognition:

```text
Connected Cities
```

Use:

```text
DSU
```

or

```text
DFS
```

---

# Dynamic Connectivity

Recognition:

```text
Edges Added

Queries Asked
```

Examples:

```text
Are A and B Connected?

After Merge?
```

DSU shines here.

---

# Kruskal's MST

Most important DSU application.

Recognition:

```text
Minimum Spanning Tree
```

---

Process edges:

```text
Smallest Weight First
```

---

Take edge only if:

```text
Different Components
```

---

Template

```cpp
sort(edges.begin(),
     edges.end());

for (auto edge : edges) {

    if (find(u)
        != find(v)) {

        take_edge();

        unite(u, v);
    }
}
```

---

# DSU vs DFS

| DFS | DSU |
|------|------|
| Traversal | Connectivity |
| Static Graph | Dynamic Graph |
| O(V+E) | Near O(1) |
| Components | Components |

---

# Complete DSU Skeleton

```cpp
class DSU {

public:

    vector<int> parent;
    vector<int> size;

    DSU(int n) {

        parent.resize(n);
        size.resize(n, 1);

        for (int i = 0;
             i < n;
             i++) {

            parent[i] = i;
        }
    }

    int find(int x) {

        if (parent[x] == x)
            return x;

        return parent[x] =
               find(parent[x]);
    }

    void unite(
        int a,
        int b
    ) {

        a = find(a);
        b = find(b);

        if (a == b)
            return;

        if (size[a]
            < size[b]) {

            swap(a, b);
        }

        parent[b] = a;

        size[a] += size[b];
    }
};
```

---

# Common Problems

### Easy

```text
Find Connected Components

Friend Circles

Number Of Provinces
```

---

### Medium

```text
Redundant Connection

Accounts Merge

Graph Connectivity
```

---

### Hard

```text
Kruskal MST

Dynamic Connectivity

Union Find With Queries
```

---

# Common Mistakes

## Forgetting Find Before Union

Wrong:

```cpp
parent[b] = a;
```

---

Correct:

```cpp
parent[find(b)] =
parent[find(a)];
```

---

## No Path Compression

Can degrade to:

```text
O(n)
```

---

## No Union By Size

Trees become deep.

Performance drops.

---

## Counting Components Incorrectly

Always:

```cpp
find(i)
```

before counting leaders.

---

# Recognition Cheat Sheet

If problem says:

```text
Merge Groups
```

Think:

```text
DSU
```

---

If problem says:

```text
Connected Components
```

Think:

```text
DFS

or

DSU
```

---

If problem says:

```text
Dynamic Connectivity
```

Think:

```text
DSU
```

immediately.

---

If problem says:

```text
Minimum Spanning Tree
```

Think:

```text
Kruskal
+
DSU
```

---

# Quick Memory Trick

```text
Find
    ↓
Leader

Union
    ↓
Merge Components

Path Compression
    ↓
Flatten Tree

Union By Size
    ↓
Keep Tree Small
```

---

# Connection To Other Patterns

```text
DSU
    ↓
Connected Components

DSU
    ↓
Cycle Detection

DSU
    ↓
Friend Circles

DSU
    ↓
Kruskal MST
```

---

# One-Line Summary

```text
DSU efficiently maintains connected components using Find and Union operations with near O(1) complexity.
```
