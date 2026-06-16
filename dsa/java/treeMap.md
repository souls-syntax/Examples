
# Java TreeMap Cheat Sheet

## What is TreeMap?

`TreeMap` stores:

```text
Key → Value
```

Just like `HashMap`, but keys are automatically kept **sorted**.

Internally implemented using a:

```text
Red-Black Tree
(Self-Balancing BST)
```

---

# TreeMap Characteristics

```text
Sorted by Key
No Duplicate Keys
Allows Duplicate Values
O(log n) Operations
```

---

# Import

```java
import java.util.TreeMap;
```

---

# Creating a TreeMap

```java
TreeMap<Integer, String> map =
        new TreeMap<>();
```

---

# Put Elements

```java
map.put(3, "C");
map.put(1, "A");
map.put(2, "B");
```

Stored as:

```text
{
 1=A,
 2=B,
 3=C
}
```

Keys sorted automatically.

---

# Access Values

```java
map.get(1);
```

Output:

```java
"A"
```

---

# Check Key

```java
map.containsKey(2);
```

Output:

```java
true
```

---

# Check Value

```java
map.containsValue("B");
```

---

# Remove

```java
map.remove(2);
```

---

# Size

```java
map.size();
```

---

# Is Empty

```java
map.isEmpty();
```

---

# Iterate Through TreeMap

## Keys

```java
for (Integer key : map.keySet()) {

    System.out.println(key);
}
```

---

## Values

```java
for (String value : map.values()) {

    System.out.println(value);
}
```

---

## Entries

```java
for (
    Map.Entry<Integer,String> e
        : map.entrySet()
) {

    System.out.println(
        e.getKey() + " " +
        e.getValue()
    );
}
```

---

# First Key

Smallest key.

```java
map.firstKey();
```

Example:

```text
1
```

---

# Last Key

Largest key.

```java
map.lastKey();
```

Example:

```text
3
```

---

# Ceiling Key

Smallest key ≥ target.

```java
map.ceilingKey(5);
```

Example:

Keys:

```text
1 3 7 10
```

```java
map.ceilingKey(5);
```

Output:

```text
7
```

---

# Floor Key

Largest key ≤ target.

```java
map.floorKey(5);
```

Output:

```text
3
```

---

# Higher Key

Strictly greater.

```java
map.higherKey(3);
```

Output:

```text
7
```

---

# Lower Key

Strictly smaller.

```java
map.lowerKey(3);
```

Output:

```text
1
```

---

# Poll First Entry

Remove smallest key.

```java
map.pollFirstEntry();
```

---

# Poll Last Entry

Remove largest key.

```java
map.pollLastEntry();
```

---

# Descending Map

```java
map.descendingMap();
```

Output:

```text
10
7
3
1
```

---

# Custom Ordering

Descending TreeMap.

```java
TreeMap<Integer,String> map =
    new TreeMap<>(
        Collections.reverseOrder()
    );
```

---

# HashMap vs TreeMap

| Feature      | HashMap | TreeMap  |
| ------------ | ------- | -------- |
| Ordering     | No      | Sorted   |
| Lookup       | O(1)    | O(log n) |
| Insert       | O(1)    | O(log n) |
| Remove       | O(1)    | O(log n) |
| floorKey()   | No      | Yes      |
| ceilingKey() | No      | Yes      |

---

# TreeMap vs TreeSet

Think:

```text
TreeSet
=
TreeMap Keys Only
```

---

Example:

```java
TreeSet<Integer> set;
```

Stores:

```text
10
20
30
```

---

```java
TreeMap<Integer,String> map;
```

Stores:

```text
10 -> A
20 -> B
30 -> C
```

---

# Common Interview Pattern

## Frequency Count + Sorted Order

HashMap:

```java
HashMap<Character,Integer>
```

Fast.

Unordered.

---

TreeMap:

```java
TreeMap<Character,Integer>
```

Sorted automatically.

---

Example:

```text
Input:
banana
```

Output:

```text
a -> 3
b -> 1
n -> 2
```

Sorted alphabetically.

---

# Range Queries

Keys:

```text
10 20 30 40 50
```

Find nearest values:

```java
floorKey(35);    // 30

ceilingKey(35);  // 40
```

Very common interview usage.

---

# NavigableMap

TreeMap implements:

```java
NavigableMap
```

Provides:

```java
floorKey()

ceilingKey()

higherKey()

lowerKey()
```

---

# Time Complexity

Because TreeMap uses a Red-Black Tree:

| Operation   | Complexity |
| ----------- | ---------- |
| put         | O(log n)   |
| get         | O(log n)   |
| remove      | O(log n)   |
| containsKey | O(log n)   |
| firstKey    | O(log n)   |
| lastKey     | O(log n)   |
| floorKey    | O(log n)   |
| ceilingKey  | O(log n)   |

---

# Common Interview Questions

## Q1

Why is TreeMap slower than HashMap?

Answer:

```text
TreeMap uses BST

HashMap uses Hash Table
```

---

## Q2

When should TreeMap be used?

```text
Need Sorted Keys
Need floor/ceiling
Need range queries
```

---

## Q3

Can TreeMap store null key?

Modern Java:

```text
No
```

Throws:

```java
NullPointerException
```

---

## Q4

Can values be null?

```text
Yes
```

---

# Most Important Methods

```java
put()

get()

remove()

containsKey()

firstKey()

lastKey()

floorKey()

ceilingKey()

higherKey()

lowerKey()

pollFirstEntry()

pollLastEntry()
```

---

# Interview Rules

### Need Fast Lookup

```java
HashMap
```

O(1)

---

### Need Sorted Keys

```java
TreeMap
```

O(log n)

---

### Need Closest Smaller Key

```java
floorKey()
```

---

### Need Closest Larger Key

```java
ceilingKey()
```

---

### Need Strictly Larger

```java
higherKey()
```

---

### Need Strictly Smaller

```java
lowerKey()
```

---

# Quick Memory Trick

```text
HashMap
    ↓
Fast

TreeMap
    ↓
Sorted
```

---

# One-Line Summary

```text
TreeMap = HashMap + Automatic Sorting + BST Operations
```
