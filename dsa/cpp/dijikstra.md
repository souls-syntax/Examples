# Dijkstra's Algorithm Pattern Handbook

## What is Dijkstra?

Dijkstra finds:

```text
Shortest Path

From One Source

To All Other Nodes
```

in a graph with:

```text
Non-Negative Edge Weights
```

---

# Recognition

Use Dijkstra when you see:

```text
Shortest Path

Minimum Cost

Minimum Distance

Minimum Time

Minimum Effort

Weighted Graph
```

Keywords:

```text
Cost

Weight

Distance

Time

Price
```

---

# Requirements

Works when:

```text
Edge Weight >= 0
```

---

Does NOT work correctly with:

```text
Negative Weights
```

Use:

```text
Bellman Ford
```

instead.

---

# BFS vs Dijkstra

BFS:

```text
All Edge Weights = 1
```

---

Dijkstra:

```text
Arbitrary Positive Weights
```

---

Think:

```text
Dijkstra
=
BFS
+
Priority Queue
```

---

# Core Idea

Always process:

```text
Closest Unprocessed Node
```

first.

---

# Data Structures

Adjacency List:

```cpp
vector<vector<pair<int,int>>> adj;
```

Meaning:

```text
(node, weight)
```

---

Distance Array:

```cpp
vector<long long> dist(
    n,
    INF
);
```

---

Priority Queue:

```cpp
priority_queue<
    pair<long long,int>,
    vector<pair<long long,int>>,
    greater<pair<long long,int>>
> pq;
```

Min Heap.

---

# Standard Template

```cpp
vector<long long> dist(
    n,
    INF
);

priority_queue<
    pair<long long,int>,
    vector<pair<long long,int>>,
    greater<pair<long long,int>>
> pq;

dist[src] = 0;

pq.push({0, src});

while (!pq.empty()) {

    auto [d, node] =
        pq.top();

    pq.pop();

    if (d > dist[node])
        continue;

    for (auto [nxt, wt]
         : adj[node]) {

        if (dist[node] + wt
            < dist[nxt]) {

            dist[nxt] =
                dist[node] + wt;

            pq.push({
                dist[nxt],
                nxt
            });
        }
    }
}
```

---

# Relaxation

Most important concept.

---

Current:

```text
dist[v]
```

Known shortest distance.

---

Check:

```text
Can I Improve It?
```

---

Formula

```cpp
if (dist[u] + wt
    < dist[v]) {

    dist[v] =
        dist[u] + wt;
}
```

Called:

```text
Relaxation
```

---

# Example

Edge:

```text
1 --(5)--> 2
```

Current:

```text
dist[1] = 3

dist[2] = 20
```

Possible:

```text
3 + 5 = 8
```

Better than:

```text
20
```

Update:

```text
dist[2] = 8
```

---

# Why Priority Queue?

Need:

```text
Smallest Distance
```

quickly.

---

Priority Queue gives:

```text
O(log n)
```

access.

---

# Dijkstra Flow

```text
Start Source
       ↓
Distance = 0
       ↓
Extract Closest Node
       ↓
Relax Neighbors
       ↓
Repeat
```

---

# Weighted Graph Example

```text
1 --4--> 2

1 --1--> 3

3 --2--> 2
```

Source:

```text
1
```

Shortest:

```text
1 → 3 → 2

Cost = 3
```

Not:

```text
1 → 2

Cost = 4
```

---

# Adjacency List Construction

Undirected:

```cpp
adj[u].push_back({
    v,
    wt
});

adj[v].push_back({
    u,
    wt
});
```

---

Directed:

```cpp
adj[u].push_back({
    v,
    wt
});
```

Only one direction.

---

# Complexity

Using Min Heap:

```text
Time:

O((V + E) log V)
```

---

Space:

```text
O(V)
```

---

# Why "Stale Entries" Exist?

Example:

```text
Node 5

Distance = 20
```

Later:

```text
Distance = 10
```

Both may exist inside heap.

---

Handle using:

```cpp
if (d > dist[node])
    continue;
```

Ignore old entry.

---

# Single Destination

Need:

```text
Shortest Path

Source → Destination
```

---

Optimization:

```cpp
if (node == target)
    break;
```

Possible because shortest path already finalized.

---

# Recover Path

Need actual path.

Store:

```cpp
vector<int> parent(
    n,
    -1
);
```

---

When relaxing:

```cpp
parent[v] = u;
```

---

Build path:

```text
destination

↓

parent

↓

parent

↓

source
```

Reverse at end.

---

# Multi Source Dijkstra

Start from multiple nodes.

---

Initialize:

```cpp
for (all sources) {

    dist[source] = 0;

    pq.push({
        0,
        source
    });
}
```

---

Useful for:

```text
Nearest Facility

Nearest Hospital

Multi Start Problems
```

---

# Dijkstra vs BFS

| BFS | Dijkstra |
|------|------|
| Unweighted | Weighted |
| Queue | Priority Queue |
| O(V+E) | O((V+E)logV) |
| Distance +1 | Distance + Weight |

---

# Dijkstra vs Floyd Warshall

| Dijkstra | Floyd |
|-----------|-----------|
| Single Source | All Pairs |
| Sparse Graphs | Dense Graphs |
| O((V+E)logV) | O(V³) |

---

# Common Problems

### Easy

```text
Network Delay Time

Path With Minimum Cost
```

---

### Medium

```text
Cheapest Flights

Minimum Effort Path

Shortest Path In Weighted Graph
```

---

### Hard

```text
K Shortest Paths

State Dijkstra

Grid Dijkstra
```

---

# Grid Dijkstra

Recognition:

```text
Weighted Grid

Minimum Cost Path
```

---

State:

```cpp
{
    cost,
    row,
    col
}
```

Priority Queue stores:

```text
Minimum Cost Cell
```

first.

---

# Common Mistakes

## Using BFS On Weighted Graph

Wrong.

If:

```text
Weight != 1
```

Think:

```text
Dijkstra
```

---

## Forgetting Stale Check

Need:

```cpp
if (d > dist[node])
    continue;
```

---

## Using int Instead Of long long

Large weights.

Use:

```cpp
long long
```

for distances.

---

## Negative Edges

Dijkstra assumes:

```text
Non Negative Weights
```

---

# Recognition Cheat Sheet

If problem says:

```text
Shortest Path
```

Check:

```text
Weighted?
```

---

If:

```text
No
```

Use:

```text
BFS
```

---

If:

```text
Yes
```

Use:

```text
Dijkstra
```

---

If:

```text
Negative Weight
```

Use:

```text
Bellman Ford
```

---

# Quick Memory Trick

```text
BFS
    ↓
Unweighted

Dijkstra
    ↓
Weighted

Priority Queue
    ↓
Closest Node First
```

---

# Connection To Other Patterns

```text
BFS
    ↓
Dijkstra

Dijkstra
    ↓
Shortest Path

Dijkstra
    ↓
Minimum Cost Problems

Dijkstra
    ↓
Grid Path Problems
```

---

# One-Line Summary

```text
Dijkstra repeatedly expands the closest node using a min-heap to compute shortest paths in graphs with non-negative edge weights.
```
