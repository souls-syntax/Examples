# Floyd-Warshall Algorithm Pattern Handbook

## What is Floyd-Warshall?

Floyd-Warshall finds:

```text
Shortest Paths

Between Every Pair Of Nodes
```

Also called:

```text
All-Pairs Shortest Path (APSP)
```

---

# Recognition

Use Floyd-Warshall when you see:

```text
Shortest Path Between Any Two Nodes

Distance Between Every Pair

All-Pairs Shortest Path

Transitive Closure

Small Graph
```

Keywords:

```text
Every Pair

All Cities

All Nodes

Distance Matrix
```

---

# Core Idea

Try every node as an:

```text
Intermediate Node
```

between every pair.

---

Instead of:

```text
i ----> j
```

Check:

```text
i -> k -> j
```

---

Question:

```text
Does Going Through k

Give A Shorter Path?
```

---

# DP Interpretation

State:

```text
dist[i][j]
```

Meaning:

```text
Shortest Distance

From i To j
```

---

Transition:

```text
dist[i][j]

=

min(
    dist[i][j],

    dist[i][k]
    +
    dist[k][j]
)
```

---

# The Famous Formula

```cpp
dist[i][j] =
    min(
        dist[i][j],
        dist[i][k] +
        dist[k][j]
    );
```

This IS Floyd-Warshall.

---

# Standard Template

```cpp
for (int k = 0;
     k < n;
     k++) {

    for (int i = 0;
         i < n;
         i++) {

        for (int j = 0;
             j < n;
             j++) {

            dist[i][j] =
                min(
                    dist[i][j],
                    dist[i][k]
                    +
                    dist[k][j]
                );
        }
    }
}
```

---

# Initialization

Distance matrix:

```cpp
vector<vector<long long>>
dist(
    n,
    vector<long long>(
        n,
        INF
    )
);
```

---

Distance to self:

```cpp
for (int i = 0;
     i < n;
     i++) {

    dist[i][i] = 0;
}
```

---

Add edges:

```cpp
dist[u][v] = wt;
```

For undirected graph:

```cpp
dist[v][u] = wt;
```

also.

---

# Example

Graph:

```text
1 --3--> 2

2 --2--> 3

1 --10--> 3
```

Initially:

```text
1 → 3 = 10
```

---

Using:

```text
1 → 2 → 3
```

Cost:

```text
3 + 2 = 5
```

Update:

```text
1 → 3 = 5
```

---

# Why k Loop First?

Most common interview question.

Correct:

```cpp
k

i

j
```

---

Reason:

```text
Build Solutions

Using First k Nodes
As Intermediates
```

---

Wrong order:

```cpp
i

j

k
```

breaks DP logic.

---

# Complexity

Time:

```text
O(V³)
```

---

Space:

```text
O(V²)
```

---

# When To Use?

Good:

```text
n <= 500
```

approximately.

---

Bad:

```text
n = 100000
```

Impossible.

---

# Floyd vs Dijkstra

## Dijkstra

```text
One Source

To All Nodes
```

---

Complexity:

```text
O((V+E)logV)
```

---

## Floyd

```text
All Sources

To All Nodes
```

---

Complexity:

```text
O(V³)
```

---

# Comparison Table

| Algorithm | Purpose |
|------------|------------|
| BFS | Unweighted Shortest Path |
| Dijkstra | Single Source Weighted |
| Floyd | All Pairs Weighted |
| Bellman Ford | Negative Weights |

---

# Negative Edges

Floyd supports:

```text
Negative Edge Weights
```

---

Example:

```text
A -> B = -5
```

Allowed.

---

# Negative Cycles

Floyd can detect:

```text
Negative Cycles
```

---

Check:

```cpp
dist[i][i]
```

after algorithm.

---

If:

```cpp
dist[i][i] < 0
```

Negative cycle exists.

---

Reason:

```text
Node Reaches Itself

With Negative Cost
```

Impossible otherwise.

---

# Transitive Closure

Another application.

Question:

```text
Can i Reach j ?
```

---

Replace:

```text
Distance
```

with:

```text
Reachability
```

---

Template

```cpp
reach[i][j] |=
(
    reach[i][k]
    &&
    reach[k][j]
);
```

---

# Shortest Cycle

Can be solved using:

```text
Floyd-Warshall
```

in some formulations.

---

# Path Reconstruction

Need actual path.

Store:

```cpp
next[i][j]
```

matrix.

---

When updating:

```cpp
next[i][j] =
    next[i][k];
```

---

Recover path later.

---

# Common Problems

### Easy

```text
City Distance Matrix

Transitive Closure
```

---

### Medium

```text
Find The City
With Smallest Reachable Nodes

Network Distance Matrix
```

---

### Hard

```text
Negative Cycle Detection

Path Reconstruction

Graph Closure Problems
```

---

# Common Mistakes

## Integer Overflow

Bad:

```cpp
dist[i][k]
+
dist[k][j]
```

when either is:

```text
INF
```

---

Safe:

```cpp
if (
    dist[i][k] != INF
    &&
    dist[k][j] != INF
)
```

before updating.

---

## Wrong Loop Order

Correct:

```cpp
k

i

j
```

---

Wrong:

```cpp
i

j

k
```

---

## Using Floyd On Huge Graphs

Remember:

```text
O(V³)
```

---

# Recognition Cheat Sheet

If problem says:

```text
Shortest Path Between Any Pair
```

Think:

```text
Floyd
```

---

If problem says:

```text
Distance Matrix
```

Think:

```text
Floyd
```

---

If problem says:

```text
All Cities
```

Think:

```text
Floyd
```

---

If graph is:

```text
Small
```

Think:

```text
Floyd
```

---

# Quick Memory Trick

```text
Dijkstra
    ↓
One Source

Floyd
    ↓
Every Source

Try Every Node
As Intermediate
```

---

# Connection To Other Patterns

```text
BFS
    ↓
Unweighted

Dijkstra
    ↓
Weighted

Floyd
    ↓
All Pairs
```

---

# One-Line Summary

```text
Floyd-Warshall computes shortest paths between every pair of nodes by repeatedly allowing intermediate vertices.
```
