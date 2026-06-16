# Java Streams Cheat Sheet

## What are Streams?

Streams provide a functional way to process collections and arrays.

Instead of:

```java
int sum = 0;

for (int x : arr) {
    sum += x;
}
```

Use:

```java
int sum = Arrays.stream(arr).sum();
```

---

# Imports

```java
import java.util.*;
import java.util.stream.*;
```

---

# Creating Streams

## From Array

```java
int[] arr = {1, 2, 3, 4, 5};

IntStream stream =
    Arrays.stream(arr);
```

---

## From List

```java
List<Integer> list =
    Arrays.asList(1, 2, 3);

Stream<Integer> stream =
    list.stream();
```

---

## Empty Stream

```java
Stream.empty();
```

---

## Stream of Values

```java
Stream.of(1, 2, 3, 4);
```

---

# Common Operations

Streams generally follow:

```java
source
    .intermediateOps()
    .terminalOp();
```

Example:

```java
Arrays.stream(arr)
      .filter(x -> x > 2)
      .sum();
```

---

# filter()

Keep matching elements.

```java
int[] result =
    Arrays.stream(arr)
          .filter(x -> x > 2)
          .toArray();
```

Input:

```java
[1,2,3,4,5]
```

Output:

```java
[3,4,5]
```

---

# map()

Transform elements.

```java
int[] squares =
    Arrays.stream(arr)
          .map(x -> x * x)
          .toArray();
```

Input:

```java
[1,2,3]
```

Output:

```java
[1,4,9]
```

---

# sorted()

```java
List<Integer> sorted =
    list.stream()
        .sorted()
        .toList();
```

---

## Descending Sort

```java
List<Integer> sorted =
    list.stream()
        .sorted(
            Comparator.reverseOrder()
        )
        .toList();
```

---

# distinct()

Remove duplicates.

```java
List<Integer> result =
    list.stream()
        .distinct()
        .toList();
```

Input:

```java
[1,1,2,2,3]
```

Output:

```java
[1,2,3]
```

---

# limit()

Take first n elements.

```java
list.stream()
    .limit(3)
    .toList();
```

---

# skip()

Skip first n elements.

```java
list.stream()
    .skip(2)
    .toList();
```

---

# forEach()

```java
list.stream()
    .forEach(System.out::println);
```

---

# count()

```java
long count =
    list.stream()
        .count();
```

---

# findFirst()

```java
Optional<Integer> x =
    list.stream()
        .findFirst();
```

---

# anyMatch()

```java
boolean found =
    list.stream()
        .anyMatch(x -> x > 10);
```

---

# allMatch()

```java
boolean result =
    list.stream()
        .allMatch(x -> x > 0);
```

---

# noneMatch()

```java
boolean result =
    list.stream()
        .noneMatch(x -> x < 0);
```

---

# min()

```java
int min =
    list.stream()
        .min(Integer::compareTo)
        .get();
```

---

# max()

```java
int max =
    list.stream()
        .max(Integer::compareTo)
        .get();
```

---

# reduce()

Used for custom aggregation.

### Sum

```java
int sum =
    list.stream()
        .reduce(
            0,
            (a, b) -> a + b
        );
```

### Product

```java
int product =
    list.stream()
        .reduce(
            1,
            (a, b) -> a * b
        );
```

---

# Collect to List

```java
List<Integer> result =
    list.stream()
        .filter(x -> x > 2)
        .toList();
```

Older Java:

```java
.collect(Collectors.toList());
```

---

# Joining Strings

```java
String result =
    list.stream()
        .map(String::valueOf)
        .collect(
            Collectors.joining(",")
        );
```

Output:

```java
"1,2,3"
```

---

# Arrays + Streams

## Sum

```java
Arrays.stream(arr)
      .sum();
```

---

## Max

```java
Arrays.stream(arr)
      .max()
      .getAsInt();
```

---

## Min

```java
Arrays.stream(arr)
      .min()
      .getAsInt();
```

---

## Average

```java
Arrays.stream(arr)
      .average()
      .getAsDouble();
```

---

# Primitive Streams

## IntStream

```java
IntStream.range(0, 5);
```

Output:

```java
0 1 2 3 4
```

---

## Inclusive Range

```java
IntStream.rangeClosed(1, 5);
```

Output:

```java
1 2 3 4 5
```

---

# Boxing & Unboxing

## int → Integer

```java
Arrays.stream(arr)
      .boxed()
      .toList();
```

---

## Integer → int

```java
list.stream()
    .mapToInt(Integer::intValue)
    .toArray();
```

---

# Frequency Map

```java
Map<Character, Long> freq =
    s.chars()
     .mapToObj(c -> (char)c)
     .collect(
         Collectors.groupingBy(
             c -> c,
             Collectors.counting()
         )
     );
```

---

# Grouping

```java
Map<Integer, List<Integer>> groups =
    list.stream()
        .collect(
            Collectors.groupingBy(
                x -> x % 2
            )
        );
```

Result:

```java
{
 0=[2,4,6],
 1=[1,3,5]
}
```

---

# Common Interview Patterns

## Even Numbers

```java
list.stream()
    .filter(x -> x % 2 == 0)
    .toList();
```

---

## Squares

```java
list.stream()
    .map(x -> x * x)
    .toList();
```

---

## Sum

```java
list.stream()
    .mapToInt(Integer::intValue)
    .sum();
```

---

## Remove Duplicates

```java
list.stream()
    .distinct()
    .toList();
```

---

## Sort Descending

```java
list.stream()
    .sorted(
        Comparator.reverseOrder()
    )
    .toList();
```

---

## Top K After Sorting

```java
list.stream()
    .sorted(
        Comparator.reverseOrder()
    )
    .limit(k)
    .toList();
```

---

# Stream Pipeline

```java
list.stream()
    .filter(...)
    .map(...)
    .sorted(...)
    .limit(...)
    .toList();
```

Think:

```text
Data
 ↓
Filter
 ↓
Transform
 ↓
Sort
 ↓
Collect
```

---

# Time Complexity

| Operation | Complexity |
| --------- | ---------- |
| filter    | O(n)       |
| map       | O(n)       |
| count     | O(n)       |
| distinct  | O(n) avg   |
| sorted    | O(n log n) |
| collect   | O(n)       |
| reduce    | O(n)       |

---

# Most Important Methods

```java
filter()

map()

sorted()

distinct()

limit()

skip()

forEach()

count()

findFirst()

anyMatch()

allMatch()

reduce()

collect()

toList()
```

---

# Interview Rules

### Use Streams When

* Filtering
* Mapping
* Summing
* Grouping
* Sorting
* Converting collections

### Avoid Streams When

* Complex nested loops
* Performance-critical competitive programming
* Heavy index-based logic

---

# 90% DSA Stream Usage

```java
list.stream()
    .filter(...)
    .map(...)
    .sorted(...)
    .toList();
```

```java
Arrays.stream(arr)
      .sum();

Arrays.stream(arr)
      .max()
      .getAsInt();
```

```java
list.stream()
    .collect(
        Collectors.groupingBy(...)
    );
```

If you know `filter`, `map`, `sorted`, `distinct`, `collect`, `reduce`, and `groupingBy`, you already know most of what gets asked about Streams in interviews.
