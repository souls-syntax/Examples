# Java TreeSet Cheat Sheet

## What is TreeSet?

`TreeSet` stores **unique elements in sorted order**.

Internally implemented using a **Red-Black Tree (Self-Balancing BST)**.

```java
import java.util.TreeSet;

TreeSet<Integer> set = new TreeSet<>();
```

---

# Properties

* Elements are automatically sorted
* No duplicates allowed
* Stores unique values only
* Supports fast floor/ceiling operations
* Does **not** allow indexing (`get(i)` doesn't exist)

---

# Add Elements

```java
set.add(30);
set.add(10);
set.add(20);
set.add(10);
```

Result:

```text
[10, 20, 30]
```

Duplicate `10` ignored.

---

# Remove Elements

```java
set.remove(20);
```

---

# Search

```java
set.contains(30);
```

Returns:

```java
true
```

---

# Size & Empty

```java
set.size();

set.isEmpty();
```

---

# Iterate

```java
for (int x : set) {
    System.out.println(x);
}
```

Output:

```text
10
20
30
```

Sorted order guaranteed.

---

# First & Last

```java
set.first();   // smallest

set.last();    // largest
```

Example:

```java
TreeSet<Integer> set =
        new TreeSet<>();

set.add(10);
set.add(30);
set.add(20);

set.first();   // 10

set.last();    // 30
```

---

# Ceiling

Smallest element ≥ target.

```java
set.ceiling(25);
```

Example:

```java
[10, 20, 30, 40]
```

```java
set.ceiling(25);
```

Output:

```java
30
```

---

# Floor

Largest element ≤ target.

```java
set.floor(25);
```

Output:

```java
20
```

---

# Higher

Strictly greater.

```java
set.higher(20);
```

Output:

```java
30
```

---

# Lower

Strictly smaller.

```java
set.lower(20);
```

Output:

```java
10
```

---

# Poll First

Remove smallest.

```java
set.pollFirst();
```

---

# Poll Last

Remove largest.

```java
set.pollLast();
```

---

# Descending Order View

```java
set.descendingSet();
```

Example:

```java
[30, 20, 10]
```

---

# Custom Ordering

Descending order TreeSet:

```java
TreeSet<Integer> set =
    new TreeSet<>(
        Collections.reverseOrder()
    );
```

---

# TreeSet vs HashSet

| Feature           | HashSet  | TreeSet  |
| ----------------- | -------- | -------- |
| Ordering          | No       | Sorted   |
| Duplicates        | No       | No       |
| Search            | O(1) avg | O(log n) |
| Insert            | O(1) avg | O(log n) |
| Remove            | O(1) avg | O(log n) |
| floor()/ceiling() | No       | Yes      |

---

# Common Interview Pattern

## Find Next Greater Element

```java
TreeSet<Integer> set =
        new TreeSet<>();

set.add(10);
set.add(20);
set.add(30);

Integer next =
        set.higher(20);
```

Output:

```java
30
```

---

## Find Closest Smaller

```java
Integer prev =
        set.lower(20);
```

Output:

```java
10
```

---

## Ordered Unique Elements

```java
int[] arr =
        {5, 1, 5, 3, 2};

TreeSet<Integer> set =
        new TreeSet<>();

for (int x : arr)
    set.add(x);
```

Result:

```text
[1, 2, 3, 5]
```

Sorted + unique.

---

# Time Complexity

| Operation | Complexity |
| --------- | ---------- |
| add       | O(log n)   |
| remove    | O(log n)   |
| contains  | O(log n)   |
| first     | O(log n)   |
| last      | O(log n)   |
| floor     | O(log n)   |
| ceiling   | O(log n)   |
| higher    | O(log n)   |
| lower     | O(log n)   |

---

# Most Important Methods

```java
add(x)

remove(x)

contains(x)

first()

last()

floor(x)

ceiling(x)

lower(x)

higher(x)

pollFirst()

pollLast()
```

---

# Interview Rules

### Use HashSet When

```text
Need uniqueness only
Need fastest lookup
```

Complexity:

```text
O(1)
```

---

### Use TreeSet When

```text
Need uniqueness
Need sorted order
Need floor/ceiling
Need nearest greater/smaller element
```

Complexity:

```text
O(log n)
```

---

# Quick Interview Snippets

## Sorted Unique Elements

```java
TreeSet<Integer> set =
        new TreeSet<>();
```

---

## Smallest Element

```java
set.first();
```

---

## Largest Element

```java
set.last();
```

---

## Largest ≤ x

```java
set.floor(x);
```

---

## Smallest ≥ x

```java
set.ceiling(x);
```

---

## Strictly Greater

```java
set.higher(x);
```

---

## Strictly Smaller

```java
set.lower(x);
```

---

# Theory

Think of TreeSet as:

```text
HashSet
+
Automatic Sorting
+
BST Operations
```

That's why it's a favorite in interview problems involving:

* Ordered data
* Closest element
* Range queries
* Sliding window variants
* Leaderboard/ranking systems
