# Prim's Algorithm (Minimum Spanning Tree) Pattern Handbook

## What is Prim?

Prim finds a:

```text
Minimum Spanning Tree (MST)
```

by growing a tree one vertex at a time.

Goal:

```text
Connect All Nodes

Minimum Total Cost

No Cycles
```

---

# What is an MST?

A Minimum Spanning Tree:

```text
Connects All Nodes

Uses V - 1 Edges

Has No Cycles

Minimum Total Weight
```

---

# Recognition

Use Prim when you see:

```text
Connect Cities

Connect Computers

Network Design

Road Construction

Minimum Connection Cost
```

Keywords:

```text
Minimum Cost To Connect

Network Cost

Infrastructure Cost
```

---

# Prim vs Kruskal

## Kruskal

```text
Sort Edges

Take Cheapest Safe Edge
```

Uses:

```text
DSU
```

---

## Prim

```text
Grow Tree

One Vertex At A Time
```

Uses:

```text
Priority Queue
```

---

# Core Idea

Start with any node.

Repeatedly:

```text
Take Cheapest Edge

Leading To Unvisited Node
```

---

# Visualization

Start:

```text
1
```

Graph:

```text
1 --2-- 2

1 --4-- 3

2 --1-- 3
```

---

Step 1:

```text
Take 1 → 2
```

Cost:

```text
2
```

---

Step 2:

```text
Take 2 → 3
```

Cost:

```text
1
```

---

Total:

```text
3
```

---

# Data Structures

Adjacency List:

```cpp
vector<vector<pair<int,int>>> adj;
```

Stores:

```text
(neighbor, weight)
```

---

Visited Array:

```cpp
vector<bool> vis(n);
```

---

Priority Queue:

```cpp
priority_queue<
    pair<int,int>,
    vector<pair<int,int>>,
    greater<pair<int,int>>
> pq;
```

Stores:

```text
(weight, node)
```

---

# Standard Template

```cpp
long long mstCost = 0;

vector<bool> vis(n);

priority_queue<
    pair<int,int>,
    vector<pair<int,int>>,
    greater<pair<int,int>>
> pq;

pq.push({0, 0});

while (!pq.empty()) {

    auto [wt, node] =
        pq.top();

    pq.pop();

    if (vis[node])
        continue;

    vis[node] = true;

    mstCost += wt;

    for (auto [nxt, edgeWt]
         : adj[node]) {

        if (!vis[nxt]) {

            pq.push({
                edgeWt,
                nxt
            });
        }
    }
}
```

---

# Why Does This Work?

At every step:

```text
Choose Cheapest Edge

Connecting Tree

To New Vertex
```

Greedy choice.

Guaranteed MST.

---

# Priority Queue Meaning

Heap contains:

```text
Candidate Edges
```

leading outside current MST.

---

Always pick:

```text
Minimum Weight Edge
```

first.

---

# Example

Graph:

```text
0 --4-- 1

0 --2-- 2

2 --1-- 1
```

---

Start:

```text
0
```

Heap:

```text
(4,1)

(2,2)
```

Take:

```text
(2,2)
```

---

Now add:

```text
(1,1)
```

Take:

```text
(1,1)
```

---

Total:

```text
3
```

---

# Complexity

Priority Queue Operations:

```text
O(log V)
```

---

Total:

```text
O(E log V)
```

---

Space:

```text
O(V)
```

---

# Prim vs Kruskal Complexity

| Algorithm | Complexity |
|------------|------------|
| Kruskal | O(E log E) |
| Prim | O(E log V) |

---

# Sparse vs Dense Graphs

## Sparse

```text
Few Edges
```

Often:

```text
Kruskal
```

works great.

---

## Dense

```text
Many Edges
```

Often:

```text
Prim
```

preferred.

---

# MST Edge Count

MST always contains:

```text
V - 1 Edges
```

---

Can track:

```cpp
edgesUsed++;
```

---

Stop early:

```cpp
if (edgesUsed
    == n - 1)
    break;
```

---

# Detect Disconnected Graph

After Prim:

Check:

```text
Visited Nodes
```

---

If some node:

```text
Not Visited
```

Graph disconnected.

---

No MST exists.

---

# Prim Edge Version

Sometimes heap stores:

```text
(weight,
 from,
 to)
```

instead of:

```text
(weight,
 node)
```

Useful when actual MST edges needed.

---

Template

```cpp
(weight,
 parent,
 node)
```

---

# Recover MST Edges

Store:

```cpp
parent[node]
```

when edge selected.

---

Result:

```text
MST Structure
```

instead of only cost.

---

# Prim vs Dijkstra

Interview favorite.

---

Both use:

```text
Priority Queue
```

---

## Dijkstra

Priority:

```text
Minimum Distance
From Source
```

---

Update:

```cpp
dist[node]
```

---

## Prim

Priority:

```text
Minimum Edge Weight
```

---

Update:

```text
MST Cost
```

---

# Comparison Table

| Prim | Dijkstra |
|--------|--------|
| MST | Shortest Path |
| Edge Weight | Distance |
| Connect Graph | Reach Nodes |
| Tree Growth | Path Growth |

---

# Common Problems

### Easy

```text
Minimum Cost To Connect Cities
```

---

### Medium

```text
Min Cost Network

Connecting Points
```

---

### Hard

```text
Dense MST Problems

Geometric MST
```

---

# Common Mistakes

## Forgetting Visited Check

Need:

```cpp
if (vis[node])
    continue;
```

---

Otherwise:

```text
Duplicate Processing
```

---

## Confusing With Dijkstra

Prim:

```text
Minimum Edge
```

---

Dijkstra:

```text
Minimum Distance
```

---

Different goals.

---

## Assuming Graph Connected

Need:

```text
All Nodes Visited
```

---

## Wrong Heap Content

Heap should prioritize:

```text
Edge Weight
```

for Prim.

---

# Recognition Cheat Sheet

If problem says:

```text
Connect Everything
```

Think:

```text
MST
```

---

If problem says:

```text
Minimum Cost Network
```

Think:

```text
Prim

or

Kruskal
```

---

If graph is:

```text
Dense
```

Think:

```text
Prim
```

---

# Prim vs Kruskal Quick Rule

```text
Kruskal
    ↓
Sort Edges
    ↓
DSU

Prim
    ↓
Grow Tree
    ↓
Priority Queue
```

---

# Quick Memory Trick

```text
Start Node

↓

Cheapest Outgoing Edge

↓

Add Vertex

↓

Repeat
```

---

# Connection To Other Patterns

```text
Priority Queue
    ↓
Prim

Priority Queue
    ↓
Dijkstra

Prim
    ↓
MST

Kruskal
    ↓
MST
```

---

# One-Line Summary

```text
Prim builds a Minimum Spanning Tree by repeatedly adding the cheapest edge that connects a new vertex to the growing tree.
```
