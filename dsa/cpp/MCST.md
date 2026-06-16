# Kruskal's Algorithm (Minimum Spanning Tree) Pattern Handbook

## What is Kruskal?

Kruskal finds a:

```text
Minimum Spanning Tree (MST)
```

of a weighted graph.

Goal:

```text
Connect All Nodes

With Minimum Total Cost

Without Cycles
```

---

# What is a Spanning Tree?

For a graph with:

```text
V nodes
```

a spanning tree:

```text
Connects All Nodes

Uses Exactly V - 1 Edges

Contains No Cycles
```

---

Example

```text
1 -- 2
|  /
| /
3
```

Possible spanning tree:

```text
1 -- 2
|
3
```

---

# What is MST?

Among all spanning trees:

```text
Choose One

With Minimum Total Weight
```

---

# Recognition

Use MST when you see:

```text
Connect Cities

Connect Computers

Build Roads

Network Design

Minimum Cost Connection

Minimum Wiring Cost
```

Keywords:

```text
Minimum Cost To Connect

Connect All Nodes

Network Cost
```

---

# Core Idea

Take:

```text
Cheapest Edge First
```

but

```text
Never Create Cycle
```

---

# Why DSU?

Need fast answer for:

```text
Will This Edge Create A Cycle?
```

DSU gives:

```text
Near O(1)
```

cycle detection.

---

# Kruskal Flow

```text
Sort Edges

↓

Take Smallest Edge

↓

Cycle?

↓

No → Take Edge

Yes → Skip

↓

Repeat
```

---

# Standard Template

```cpp
sort(edges.begin(),
     edges.end());

long long mstCost = 0;

for (auto &e : edges) {

    int u  = e.u;
    int v  = e.v;
    int wt = e.w;

    if (dsu.find(u)
        != dsu.find(v)) {

        dsu.unite(u, v);

        mstCost += wt;
    }
}
```

---

# Edge Structure

Common representation:

```cpp
struct Edge {

    int u;
    int v;
    int w;

    bool operator<(
        const Edge& other
    ) const {

        return w < other.w;
    }
};
```

---

# Example

Graph:

```text
1 --1-- 2

1 --4-- 3

2 --2-- 3
```

---

Sorted edges:

```text
1

2

4
```

---

Take:

```text
1--2
```

Cost:

```text
1
```

---

Take:

```text
2--3
```

Cost:

```text
3
```

---

Skip:

```text
1--3
```

because cycle.

---

Answer:

```text
3
```

---

# Why Does It Work?

Greedy Choice:

```text
Always Take

Smallest Safe Edge
```

Safe:

```text
Does Not Create Cycle
```

---

This is guaranteed to produce:

```text
Minimum Spanning Tree
```

---

# Complexity

Sorting:

```text
O(E log E)
```

---

DSU Operations:

```text
O(E α(V))
```

---

Total:

```text
O(E log E)
```

Sorting dominates.

---

# How Many Edges In MST?

Always:

```text
V - 1
```

---

Useful optimization:

```cpp
if (edgesUsed
    == n - 1)
    break;
```

---

# Detect Impossible MST

Graph:

```text
Disconnected
```

---

Then:

```text
MST Does Not Exist
```

---

Check:

```cpp
edgesUsed
==
n - 1
```

---

If not:

```text
Disconnected Graph
```

---

# Kruskal vs Prim

## Kruskal

Grows:

```text
Edges
```

---

Works by:

```text
Sort All Edges
```

---

Uses:

```text
DSU
```

---

Complexity:

```text
O(E log E)
```

---

## Prim

Grows:

```text
Vertices
```

---

Uses:

```text
Priority Queue
```

---

Complexity:

```text
O(E log V)
```

---

# Visualization

Kruskal:

```text
Cheapest Edge

↓

Next Cheapest

↓

Next Cheapest

↓

Skip Cycles
```

---

Prim:

```text
Start Node

↓

Expand Tree
```

---

# Cycle Detection

Most important idea.

---

Before taking edge:

```cpp
if (find(u)
    == find(v))
```

Then:

```text
Cycle Exists
```

Skip edge.

---

Otherwise:

```text
Safe To Take
```

---

# DSU Integration

Required operations:

```cpp
find()

unite()
```

---

Decision:

```cpp
if (find(u)
    != find(v))
```

Take edge.

---

# Common Problems

### Easy

```text
Connect Network

Minimum Cost Roads
```

---

### Medium

```text
Min Cost To Connect Cities

Minimum Cost Network
```

---

### Hard

```text
Critical Edges

Pseudo-Critical Edges

Dynamic MST
```

---

# MST Properties

---

## Property 1

MST contains:

```text
V - 1 Edges
```

---

## Property 2

MST contains:

```text
No Cycles
```

---

## Property 3

Removing any edge:

```text
Disconnects Graph
```

---

## Property 4

Adding any edge:

```text
Creates Cycle
```

---

# Common Mistakes

## Forgetting Sort

Kruskal requires:

```cpp
sort(edges.begin(),
     edges.end());
```

---

## No DSU

Need fast cycle detection.

---

## Taking Cycle Edge

Always check:

```cpp
find(u)
!=
find(v)
```

---

## Assuming Graph Connected

Verify:

```text
Edges Used

==
V - 1
```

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
Minimum Cost Connection
```

Think:

```text
MST
```

---

If problem says:

```text
Road Construction
```

Think:

```text
MST
```

---

If graph is:

```text
Weighted
```

and

```text
Need Connection
```

Think:

```text
Kruskal
```

---

# Quick Memory Trick

```text
Sort Edges

↓

Take Cheapest

↓

Skip Cycles

↓

DSU
```

---

# Connection To Other Patterns

```text
DSU
    ↓
Kruskal

Kruskal
    ↓
Minimum Spanning Tree

MST
    ↓
Network Optimization
```

---

# One-Line Summary

```text
Kruskal builds a Minimum Spanning Tree by repeatedly taking the cheapest edge that does not form a cycle.
```
