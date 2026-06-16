# Java ArrayList Cheat Sheet

## Import

```java
import java.util.ArrayList;
import java.util.Collections;
```

---

## Creating ArrayLists

```java
// Empty ArrayList
ArrayList<Integer> list = new ArrayList<>();

// With initial capacity
ArrayList<Integer> list = new ArrayList<>(10);

// From another collection
ArrayList<Integer> copy = new ArrayList<>(list);
```

---

## Adding Elements

```java
list.add(10);          // Add to end
list.add(1, 20);       // Insert at index 1
```

---

## Accessing Elements

```java
list.get(0);           // Get element at index 0
```

---

## Updating Elements

```java
list.set(0, 100);      // Replace element at index 0
```

---

## Removing Elements

```java
list.remove(0);                    // Remove by index
list.remove(Integer.valueOf(10));  // Remove by value

list.clear();                      // Remove all elements
```

---

## Size & Empty Check

```java
list.size();       // Number of elements

list.isEmpty();    // true if empty
```

---

## Searching

```java
list.contains(20);    // true/false

list.indexOf(20);     // First occurrence

list.lastIndexOf(20); // Last occurrence
```

---

## Traversal

### Enhanced For Loop

```java
for (int x : list) {
    System.out.println(x);
}
```

### Traditional For Loop

```java
for (int i = 0; i < list.size(); i++) {
    System.out.println(list.get(i));
}
```

### forEach()

```java
list.forEach(System.out::println);
```

---

## Sorting

```java
Collections.sort(list);                 // Ascending

Collections.reverse(list);              // Reverse

Collections.sort(list, Collections.reverseOrder()); // Descending
```

---

## Conversions

### ArrayList → Array

```java
Integer[] arr = list.toArray(new Integer[0]);
```

### Array → ArrayList

```java
Integer[] arr = {1, 2, 3};

ArrayList<Integer> list =
    new ArrayList<>(Arrays.asList(arr));
```

---

## Useful Methods

| Method           | Description         |
| ---------------- | ------------------- |
| `add(x)`         | Add element         |
| `add(i, x)`      | Insert at index     |
| `get(i)`         | Access element      |
| `set(i, x)`      | Update element      |
| `remove(i)`      | Remove by index     |
| `remove(obj)`    | Remove by value     |
| `contains(x)`    | Check existence     |
| `indexOf(x)`     | First index         |
| `lastIndexOf(x)` | Last index          |
| `size()`         | Number of elements  |
| `isEmpty()`      | Check if empty      |
| `clear()`        | Remove all elements |
| `toArray()`      | Convert to array    |

---

## Streams on ArrayList

```java
int sum =
    list.stream()
        .mapToInt(Integer::intValue)
        .sum();

int max =
    list.stream()
        .mapToInt(Integer::intValue)
        .max()
        .getAsInt();

double avg =
    list.stream()
        .mapToInt(Integer::intValue)
        .average()
        .getAsDouble();
```

---

## Common Interview Patterns

### Reverse Traversal

```java
for (int i = list.size() - 1; i >= 0; i--) {
    System.out.println(list.get(i));
}
```

### Remove While Iterating

```java
list.removeIf(x -> x % 2 == 0);
```

### Find Maximum

```java
int max = Collections.max(list);
```

### Find Minimum

```java
int min = Collections.min(list);
```

---

## Time Complexity

| Operation     | Complexity     |
| ------------- | -------------- |
| `get(i)`      | O(1)           |
| `set(i, x)`   | O(1)           |
| `add(x)`      | O(1) amortized |
| `add(i, x)`   | O(n)           |
| `remove(i)`   | O(n)           |
| `contains(x)` | O(n)           |
| `indexOf(x)`  | O(n)           |
| `size()`      | O(1)           |

---

## Important Notes

* ArrayList is a resizable array.
* Stores objects, not primitives (`Integer`, not `int`).
* Maintains insertion order.
* Allows duplicate elements.
* Allows `null` values.
* Use `LinkedList` when frequent insertions/deletions in the middle are needed.
