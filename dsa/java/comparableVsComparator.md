# Java Comparable vs Comparator Cheat Sheet

## Why Do We Need Them?

Sorting primitive arrays is easy:

```java
int[] arr = {5, 2, 8, 1};

Arrays.sort(arr);
```

But for custom objects:

```java
class Student {
    String name;
    int marks;
}
```

Java doesn't know how to compare two `Student` objects.

That's where:

```text
Comparable
Comparator
```

come in.

---

# Comparable

Defines the **natural ordering** of a class.

Implemented inside the class itself.

```java
class Student implements Comparable<Student>
```

---

## compareTo()

```java
public int compareTo(Student other)
```

Rules:

```text
Negative → this < other

Zero     → equal

Positive → this > other
```

---

## Example

Sort students by marks.

```java
class Student
        implements Comparable<Student> {

    int marks;

    @Override
    public int compareTo(Student other) {

        return this.marks - other.marks;
    }
}
```

Usage:

```java
Collections.sort(students);
```

---

# Comparable Visualization

```text
Student Class
      ↓
Defines Own Sorting Logic
      ↓
Collections.sort()
```

---

# Comparator

External sorting logic.

Implemented outside the class.

```java
class StudentMarksComparator
        implements Comparator<Student>
```

---

## compare()

```java
public int compare(
        Student a,
        Student b)
```

Rules:

```text
Negative → a before b

Zero     → equal

Positive → b before a
```

---

## Example

Sort by marks.

```java
Comparator<Student> byMarks =
    (a, b) -> a.marks - b.marks;
```

Usage:

```java
Collections.sort(
    students,
    byMarks
);
```

---

# Why Comparator?

Suppose Student has:

```java
name
marks
age
```

Need multiple sorting styles.

Sort by:

```text
marks
name
age
```

Cannot have multiple `compareTo()` methods.

Use multiple Comparators.

---

# Comparator Example

## By Marks

```java
Comparator<Student> byMarks =
    (a, b) ->
        a.marks - b.marks;
```

---

## By Name

```java
Comparator<Student> byName =
    (a, b) ->
        a.name.compareTo(b.name);
```

---

## By Age

```java
Comparator<Student> byAge =
    (a, b) ->
        a.age - b.age;
```

---

# Collections.sort()

## Comparable

```java
Collections.sort(list);
```

Uses:

```java
compareTo()
```

---

## Comparator

```java
Collections.sort(
    list,
    comparator
);
```

Uses:

```java
compare()
```

---

# Arrays.sort()

## Comparable

```java
Arrays.sort(arr);
```

---

## Comparator

```java
Arrays.sort(
    arr,
    comparator
);
```

---

# Descending Order

## Numbers

```java
Collections.sort(
    list,
    Collections.reverseOrder()
);
```

---

## Custom Comparator

```java
Comparator<Student> descMarks =
    (a, b) ->
        b.marks - a.marks;
```

---

# Lambda Comparator

Modern Java.

```java
Collections.sort(
    students,
    (a, b) ->
        a.marks - b.marks
);
```

---

# Comparator Utility Methods

## Comparing Integer Field

```java
Comparator<Student> byMarks =
    Comparator.comparingInt(
        s -> s.marks
    );
```

---

## Comparing String Field

```java
Comparator<Student> byName =
    Comparator.comparing(
        s -> s.name
    );
```

---

## Reverse Order

```java
Comparator<Student> byMarksDesc =
    Comparator
        .comparingInt(
            s -> s.marks
        )
        .reversed();
```

---

# Multiple Sorting Conditions

Sort:

```text
Marks ascending
Then Name ascending
```

```java
Comparator<Student> comp =
    Comparator
        .comparingInt(
            s -> s.marks
        )
        .thenComparing(
            s -> s.name
        );
```

---

# PriorityQueue + Comparator

Very common interview use.

## Min Heap

```java
PriorityQueue<Integer> pq =
    new PriorityQueue<>();
```

---

## Max Heap

```java
PriorityQueue<Integer> pq =
    new PriorityQueue<>(
        Collections.reverseOrder()
    );
```

---

## Custom Object Heap

```java
PriorityQueue<Student> pq =
    new PriorityQueue<>(
        (a, b) ->
            a.marks - b.marks
    );
```

---

# TreeSet + Comparator

```java
TreeSet<Student> set =
    new TreeSet<>(
        (a, b) ->
            a.marks - b.marks
    );
```

TreeSet requires ordering.

---

# Common Interview Trap

Bad:

```java
return a.marks - b.marks;
```

Possible integer overflow.

Safer:

```java
return Integer.compare(
    a.marks,
    b.marks
);
```

---

# Comparable vs Comparator

| Feature        | Comparable       | Comparator      |
| -------------- | ---------------- | --------------- |
| Package        | java.lang        | java.util       |
| Method         | compareTo()      | compare()       |
| Location       | Inside Class     | Outside Class   |
| Sorting Styles | One              | Multiple        |
| Modifies Class | Yes              | No              |
| Common Use     | Natural Ordering | Custom Ordering |

---

# Real World Example

## Comparable

```text
Student naturally sorted by Roll Number
```

Implemented inside Student.

---

## Comparator

```text
Sort Student by:
Marks
Name
Age
CGPA
```

Different comparators.

---

# Most Common Interview Patterns

## Sort Integer List

```java
Collections.sort(list);
```

---

## Sort Descending

```java
Collections.sort(
    list,
    Collections.reverseOrder()
);
```

---

## Sort Strings by Length

```java
Collections.sort(
    words,
    (a, b) ->
        a.length() - b.length()
);
```

---

## Sort 2D Array by First Column

```java
Arrays.sort(
    arr,
    (a, b) ->
        Integer.compare(
            a[0],
            b[0]
        )
);
```

---

## Sort 2D Array by Second Column

```java
Arrays.sort(
    arr,
    (a, b) ->
        Integer.compare(
            a[1],
            b[1]
        )
);
```

---

## PriorityQueue Max Heap

```java
PriorityQueue<Integer> pq =
    new PriorityQueue<>(
        Collections.reverseOrder()
    );
```

---

# Frequently Asked Questions

### Q1

How many Comparable implementations can a class have?

```text
One
```

---

### Q2

How many Comparators can exist?

```text
Unlimited
```

---

### Q3

Which is preferred?

```text
Comparable
```

For natural ordering.

```text
Comparator
```

For custom ordering.

---

### Q4

Which is used more in interviews?

```text
Comparator
```

Especially with:

* Arrays.sort()
* Collections.sort()
* TreeSet
* TreeMap
* PriorityQueue

---

# Quick Interview Rules

### Natural Order

```java
implements Comparable<T>
```

---

### Custom Order

```java
implements Comparator<T>
```

---

### Comparable Method

```java
compareTo()
```

---

### Comparator Method

```java
compare()
```

---

### Max Heap

```java
Collections.reverseOrder()
```

---

### Safe Integer Comparison

```java
Integer.compare(a, b)
```

---

# One-Line Summary

```text
Comparable = "I know how to sort myself."

Comparator = "I'll tell you how to sort something."
```
