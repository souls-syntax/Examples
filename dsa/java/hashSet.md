# Java HashMap, HashSet & PriorityQueue Cheat Sheet

## HashMap

Stores key-value pairs.

```java
import java.util.HashMap;

HashMap<String, Integer> map = new HashMap<>();
```

---

# HashMap Operations

## Insert

```java
map.put("Alice", 90);

map.put("Bob", 80);
```

---

## Access

```java
map.get("Alice");      // 90

map.get("Unknown");    // null
```

---

## Access with Default

```java
map.getOrDefault("Tom", 0);
```

---

## Check Existence

```java
map.containsKey("Alice");

map.containsValue(90);
```

---

## Remove

```java
map.remove("Alice");
```

---

## Size & Empty

```java
map.size();

map.isEmpty();
```

---

## Iterate Keys

```java
for (String key : map.keySet()) {
    System.out.println(key);
}
```

---

## Iterate Values

```java
for (int value : map.values()) {
    System.out.println(value);
}
```

---

## Iterate Key-Value Pairs

```java
for (Map.Entry<String, Integer> entry : map.entrySet()) {

    String key = entry.getKey();

    int value = entry.getValue();
}
```

---

## Frequency Count Pattern

Most common interview usage.

```java
HashMap<Character, Integer> freq =
        new HashMap<>();

for (char c : s.toCharArray()) {

    freq.put(
        c,
        freq.getOrDefault(c, 0) + 1
    );
}
```

---

## Time Complexity

| Operation   | Complexity   |
| ----------- | ------------ |
| put         | O(1) average |
| get         | O(1) average |
| remove      | O(1) average |
| containsKey | O(1) average |

---

# HashSet

Stores unique elements.

```java
import java.util.HashSet;

HashSet<Integer> set =
        new HashSet<>();
```

---

## Add

```java
set.add(10);

set.add(20);

set.add(10);
```

Result:

```text
[10, 20]
```

Duplicates ignored.

---

## Check Existence

```java
set.contains(10);
```

---

## Remove

```java
set.remove(10);
```

---

## Size

```java
set.size();
```

---

## Iterate

```java
for (int x : set) {
    System.out.println(x);
}
```

---

## Convert Array → Set

```java
HashSet<Integer> set =
    new HashSet<>(
        Arrays.asList(1, 2, 3)
    );
```

---

## Common Interview Pattern

Detect duplicates.

```java
HashSet<Integer> seen =
        new HashSet<>();

for (int x : arr) {

    if (seen.contains(x)) {
        // duplicate found
    }

    seen.add(x);
}
```

---

## Time Complexity

| Operation | Complexity   |
| --------- | ------------ |
| add       | O(1) average |
| remove    | O(1) average |
| contains  | O(1) average |

---

# PriorityQueue (Heap)

Default:

```java
Min Heap
```

Smallest element stays at top.

---

## Create Min Heap

```java
import java.util.PriorityQueue;

PriorityQueue<Integer> pq =
        new PriorityQueue<>();
```

---

## Insert

```java
pq.offer(10);

pq.offer(5);

pq.offer(20);
```

Heap:

```text
Top
 ↓
5
```

---

## View Top

```java
pq.peek();
```

Output:

```java
5
```

---

## Remove Top

```java
pq.poll();
```

Removes smallest.

---

## Size

```java
pq.size();

pq.isEmpty();
```

---

# Max Heap

```java
PriorityQueue<Integer> pq =
    new PriorityQueue<>(
        Collections.reverseOrder()
    );
```

---

## Example

```java
PriorityQueue<Integer> pq =
    new PriorityQueue<>();

pq.offer(10);

pq.offer(5);

pq.offer(20);

System.out.println(pq.peek());
// 5

System.out.println(pq.poll());
// 5

System.out.println(pq.peek());
// 10
```

---

## Time Complexity

| Operation | Complexity |
| --------- | ---------- |
| offer     | O(log n)   |
| poll      | O(log n)   |
| peek      | O(1)       |

---

# Custom Comparator

## String Length

```java
PriorityQueue<String> pq =
    new PriorityQueue<>(
        (a, b) ->
            a.length() - b.length()
    );
```

---

## Pair Example

```java
PriorityQueue<int[]> pq =
    new PriorityQueue<>(
        (a, b) ->
            a[1] - b[1]
    );
```

Sort by second value.

---

# Common Interview Patterns

## Top K Largest

```java
PriorityQueue<Integer> pq =
        new PriorityQueue<>();
```

Keep heap size = K.

---

## Kth Largest Element

```java
offer()

if (pq.size() > k)
    poll();
```

---

## Merge K Sorted Lists

```java
PriorityQueue<Node> pq =
    new PriorityQueue<>(
        comparator
    );
```

---

## Dijkstra

```java
PriorityQueue<Pair> pq =
    new PriorityQueue<>(
        comparator
    );
```

Always process minimum distance first.

---

# HashMap vs HashSet

| Feature    | HashMap         | HashSet             |
| ---------- | --------------- | ------------------- |
| Stores     | Key-Value       | Values              |
| Duplicates | Keys unique     | Values unique       |
| Lookup     | By Key          | By Value            |
| Common Use | Frequency Count | Duplicate Detection |

---

# PriorityQueue Summary

| Heap Type | Creation                                          |
| --------- | ------------------------------------------------- |
| Min Heap  | `new PriorityQueue<>()`                           |
| Max Heap  | `new PriorityQueue<>(Collections.reverseOrder())` |

---

# Most Common Interview Snippets

## Character Frequency

```java
HashMap<Character, Integer> freq =
        new HashMap<>();

for (char c : s.toCharArray()) {

    freq.put(
        c,
        freq.getOrDefault(c, 0) + 1
    );
}
```

---

## Duplicate Detection

```java
HashSet<Integer> seen =
        new HashSet<>();

for (int x : arr) {

    if (!seen.add(x)) {

        // duplicate
    }
}
```

---

## Max Heap

```java
PriorityQueue<Integer> maxHeap =
    new PriorityQueue<>(
        Collections.reverseOrder()
    );
```

---

## Min Heap

```java
PriorityQueue<Integer> minHeap =
    new PriorityQueue<>();
```

---

# Quick Complexity Table

| Structure     | Insert   | Remove   | Search |
| ------------- | -------- | -------- | ------ |
| HashMap       | O(1)     | O(1)     | O(1)   |
| HashSet       | O(1)     | O(1)     | O(1)   |
| PriorityQueue | O(log n) | O(log n) | O(n)   |

---

# Interview Rules

1. Need frequencies → `HashMap`
2. Need uniqueness → `HashSet`
3. Need smallest/largest repeatedly → `PriorityQueue`
4. Need Top K → `PriorityQueue`
5. Need duplicate detection → `HashSet`
6. Need counting → `HashMap`
7. Need ordered extraction → `PriorityQueue`
