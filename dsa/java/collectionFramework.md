# Java Collections Framework Theory Cheat Sheet

## What is the Collections Framework?

A unified architecture for storing and manipulating groups of objects.

Provides:

```text
Interfaces
Implementations
Algorithms
```

Examples:

```java
ArrayList
LinkedList
HashSet
TreeSet
HashMap
TreeMap
PriorityQueue
ArrayDeque
```

---

# Collections Hierarchy

```text
Iterable
    │
    ▼
Collection
 ├── List
 │    ├── ArrayList
 │    └── LinkedList
 │
 ├── Set
 │    ├── HashSet
 │    └── TreeSet
 │
 └── Queue
      ├── PriorityQueue
      └── Deque
            └── ArrayDeque

Map (separate hierarchy)
 ├── HashMap
 └── TreeMap
```

⚠️ `Map` is NOT a subtype of `Collection`.

---

# List

Characteristics:

```text
Ordered
Duplicates Allowed
Index-Based Access
```

Example:

```java
[10, 20, 10, 30]
```

Valid because duplicates are allowed.

Implementations:

```java
ArrayList
LinkedList
```

---

# ArrayList

Internally:

```text
Dynamic Array
```

Visualization:

```text
Index
 0   1   2   3
[10][20][30][40]
```

---

## Strengths

Fast:

```java
get(i)
set(i, x)
```

Complexity:

```text
O(1)
```

---

## Weaknesses

Middle insertion:

```java
add(index, value)
```

Requires shifting.

```text
O(n)
```

---

## Complexity

| Operation   | Complexity |
| ----------- | ---------- |
| get         | O(1)       |
| set         | O(1)       |
| add(end)    | O(1)*      |
| add(middle) | O(n)       |
| remove      | O(n)       |

---

# LinkedList

Internally:

```text
Node ↔ Node ↔ Node
```

Each node stores:

```text
Data
Next Pointer
Previous Pointer
```

(Doubly Linked List)

---

## Strengths

Insertion/deletion at known position.

```text
O(1)
```

---

## Weaknesses

Random access.

```java
get(i)
```

Requires traversal.

```text
O(n)
```

---

## Complexity

| Operation | Complexity         |
| --------- | ------------------ |
| get       | O(n)               |
| addFirst  | O(1)               |
| addLast   | O(1)               |
| remove    | O(1) if node known |
| search    | O(n)               |

---

# ArrayList vs LinkedList

| Feature              | ArrayList     | LinkedList         |
| -------------------- | ------------- | ------------------ |
| Storage              | Dynamic Array | Doubly Linked List |
| Random Access        | O(1)          | O(n)               |
| Insert Middle        | O(n)          | O(1)*              |
| Memory Usage         | Lower         | Higher             |
| Interview Preference | Usually       | Rarely             |

---

# Set

Characteristics:

```text
No Duplicates
No Index
```

Implementations:

```java
HashSet
TreeSet
```

---

# HashSet

Internally:

```text
Hash Table
```

Properties:

```text
Unique Elements
Unordered
Fast Lookup
```

---

## Complexity

| Operation | Complexity |
| --------- | ---------- |
| add       | O(1)       |
| remove    | O(1)       |
| contains  | O(1)       |

---

## Use Cases

```text
Duplicate Detection
Membership Check
Unique Elements
```

---

# TreeSet

Internally:

```text
Red-Black Tree
(Self Balancing BST)
```

Properties:

```text
Sorted
Unique
```

---

## Complexity

| Operation | Complexity |
| --------- | ---------- |
| add       | O(log n)   |
| remove    | O(log n)   |
| contains  | O(log n)   |

---

## Extra Methods

```java
floor()
ceiling()
higher()
lower()
```

Not available in HashSet.

---

# HashSet vs TreeSet

| Feature           | HashSet | TreeSet  |
| ----------------- | ------- | -------- |
| Ordering          | No      | Sorted   |
| Duplicate Allowed | No      | No       |
| Search            | O(1)    | O(log n) |
| floor/ceiling     | No      | Yes      |

---

# Queue

FIFO:

```text
First In First Out
```

Example:

```text
Add:    1 2 3

Remove: 1
```

---

# PriorityQueue

Internally:

```text
Heap
```

Default:

```text
Min Heap
```

---

## Complexity

| Operation | Complexity |
| --------- | ---------- |
| offer     | O(log n)   |
| poll      | O(log n)   |
| peek      | O(1)       |

---

## Use Cases

```text
Top K
Dijkstra
Scheduling
Kth Largest
```

---

# Deque

Double-ended queue.

Operations:

```java
addFirst()
addLast()

removeFirst()
removeLast()
```

Implemented using:

```java
ArrayDeque
```

---

# Why ArrayDeque?

Replaces:

```java
Stack
LinkedList Queue
```

Usually faster.

---

# Map

Stores:

```text
Key → Value
```

Example:

```java
{
  "Alice" : 90,
  "Bob" : 80
}
```

Implementations:

```java
HashMap
TreeMap
```

---

# HashMap

Internally:

```text
Hash Table
```

Properties:

```text
Fast
Unordered
```

---

## Complexity

| Operation | Complexity |
| --------- | ---------- |
| put       | O(1)       |
| get       | O(1)       |
| remove    | O(1)       |

---

## Common Use

Frequency counting.

```java
freq.put(
    c,
    freq.getOrDefault(c,0)+1
);
```

---

# TreeMap

Internally:

```text
Red-Black Tree
```

Properties:

```text
Sorted Keys
```

---

## Complexity

| Operation | Complexity |
| --------- | ---------- |
| put       | O(log n)   |
| get       | O(log n)   |
| remove    | O(log n)   |

---

## Extra Methods

```java
firstKey()

lastKey()

floorKey()

ceilingKey()

higherKey()

lowerKey()
```

---

# HashMap vs TreeMap

| Feature  | HashMap | TreeMap  |
| -------- | ------- | -------- |
| Ordering | No      | Sorted   |
| Lookup   | O(1)    | O(log n) |
| Insert   | O(1)    | O(log n) |
| Remove   | O(1)    | O(log n) |

---

# Collections Utility Class

Package:

```java
java.util.Collections
```

---

## Sort

```java
Collections.sort(list);
```

---

## Reverse

```java
Collections.reverse(list);
```

---

## Shuffle

```java
Collections.shuffle(list);
```

---

## Max

```java
Collections.max(list);
```

---

## Min

```java
Collections.min(list);
```

---

## Frequency

```java
Collections.frequency(
    list,
    value
);
```

---

# Iterable vs Iterator

## Iterable

Something that can be iterated.

```java
for (int x : list)
```

Works because collections implement:

```java
Iterable
```

---

## Iterator

Object used for traversal.

```java
Iterator<Integer> it =
    list.iterator();
```

Methods:

```java
it.hasNext();

it.next();
```

---

# Fail-Fast Iterator

Modifying collection during iteration:

```java
for (Integer x : list) {
    list.remove(x);
}
```

Can throw:

```java
ConcurrentModificationException
```

---

# Interview Favorites

## Which Collection for Fast Lookup?

```text
HashMap
HashSet
```

---

## Need Sorted Unique Values?

```text
TreeSet
```

---

## Need Frequency Count?

```text
HashMap
```

---

## Need Top K Elements?

```text
PriorityQueue
```

---

## Need Ordered Key-Value Pairs?

```text
TreeMap
```

---

## Need Fast Random Access?

```text
ArrayList
```

---

## Need Stack?

```text
ArrayDeque
```

---

# Big-O Summary

| Structure     | Search   | Insert   | Delete   |
| ------------- | -------- | -------- | -------- |
| ArrayList     | O(1)*    | O(1)*    | O(n)     |
| LinkedList    | O(n)     | O(1)     | O(1)     |
| HashSet       | O(1)     | O(1)     | O(1)     |
| TreeSet       | O(log n) | O(log n) | O(log n) |
| HashMap       | O(1)     | O(1)     | O(1)     |
| TreeMap       | O(log n) | O(log n) | O(log n) |
| PriorityQueue | O(n)     | O(log n) | O(log n) |

* For indexed access or append operations.

---

# Collection Selection Guide

```text
Need ordered list?
    → ArrayList

Need uniqueness?
    → HashSet

Need sorted uniqueness?
    → TreeSet

Need key-value pairs?
    → HashMap

Need sorted key-value pairs?
    → TreeMap

Need smallest/largest repeatedly?
    → PriorityQueue

Need stack/queue?
    → ArrayDeque
```

---

# One-Line Summary

```text
ArrayList   = Dynamic Array

LinkedList  = Doubly Linked List

HashSet     = Unique + Fast

TreeSet     = Unique + Sorted

HashMap     = Key-Value + Fast

TreeMap     = Key-Value + Sorted

PriorityQueue = Heap

ArrayDeque  = Stack + Queue
```
