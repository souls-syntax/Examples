# Java equals() vs hashCode() Cheat Sheet

## Why Are They Important?

Used heavily by:

```java
HashMap
HashSet
LinkedHashMap
LinkedHashSet
```

Most Java interview questions eventually lead here.

---

# Object Class

Every Java class inherits from:

```java
Object
```

Object provides:

```java
equals()

hashCode()

toString()

getClass()
```

---

# Default equals()

```java
Object a = new Object();

Object b = new Object();

a.equals(b);
```

Output:

```text
false
```

Default implementation compares:

```text
Memory Address (Reference)
```

Equivalent to:

```java
a == b
```

---

# == vs equals()

## ==

Compares:

```text
References
```

Example:

```java
String a = new String("Java");

String b = new String("Java");

a == b
```

Output:

```text
false
```

Different objects.

---

## equals()

Compares:

```text
Contents
```

```java
a.equals(b)
```

Output:

```text
true
```

Same text.

---

# Example Class

```java
class Student {

    int id;

    Student(int id) {
        this.id = id;
    }
}
```

---

## Without equals()

```java
Student s1 =
    new Student(1);

Student s2 =
    new Student(1);

System.out.println(
    s1.equals(s2)
);
```

Output:

```text
false
```

Different objects.

---

# Overriding equals()

```java
@Override
public boolean equals(
        Object obj) {

    if (this == obj)
        return true;

    if (obj == null)
        return false;

    if (getClass() !=
        obj.getClass())
        return false;

    Student other =
        (Student) obj;

    return this.id ==
           other.id;
}
```

Now:

```java
s1.equals(s2);
```

Output:

```text
true
```

---

# hashCode()

Returns an integer representing the object.

```java
obj.hashCode();
```

Example:

```java
String s = "Java";

s.hashCode();
```

Output:

```text
Some Integer
```

---

# Why hashCode Exists

Hash-based collections need fast lookup.

Without hashing:

```text
Linear Search
O(n)
```

With hashing:

```text
Average O(1)
```

---

# HashMap Internals

When inserting:

```java
map.put(key, value);
```

Java:

```text
1. hashCode()
2. Bucket Selection
3. equals()
```

---

# Visualization

```text
HashMap

Bucket 0
Bucket 1
Bucket 2 ← hashCode()
Bucket 3
```

Hash determines bucket.

equals verifies exact object.

---

# HashSet Internals

HashSet internally uses:

```java
HashMap
```

When:

```java
set.add(obj);
```

Java calls:

```java
hashCode()

equals()
```

---

# The Contract

Most important interview topic.

---

## Rule 1

If:

```java
a.equals(b)
```

is

```text
true
```

then:

```java
a.hashCode() ==
b.hashCode()
```

MUST be true.

---

## Rule 2

If:

```java
a.hashCode() ==
b.hashCode()
```

then:

```java
a.equals(b)
```

may be:

```text
true
or
false
```

Collision possible.

---

# Hash Collision

Different objects.

Same hash.

```java
obj1.hashCode()
==
obj2.hashCode()
```

Possible.

Not an error.

---

# Interview Trap

Override:

```java
equals()
```

but NOT:

```java
hashCode()
```

Bad.

---

Example:

```java
Student s1 =
    new Student(1);

Student s2 =
    new Student(1);
```

equals:

```java
true
```

But hash codes differ.

HashSet behaves incorrectly.

---

# Correct Approach

Always override:

```java
equals()
```

and

```java
hashCode()
```

together.

---

# Typical hashCode()

```java
@Override
public int hashCode() {

    return Objects.hash(id);
}
```

---

# Objects Utility

Package:

```java
java.util.Objects
```

Useful:

```java
Objects.equals()

Objects.hash()
```

---

# Modern equals()

```java
@Override
public boolean equals(
        Object obj) {

    if (this == obj)
        return true;

    if (!(obj instanceof Student))
        return false;

    Student other =
        (Student) obj;

    return id == other.id;
}
```

---

# HashSet Example

Without overrides:

```java
HashSet<Student> set =
        new HashSet<>();

set.add(new Student(1));

set.add(new Student(1));
```

Size:

```text
2
```

Wrong logically.

---

With proper overrides:

```text
1
```

Correct.

---

# HashMap Key Example

```java
HashMap<Student,String>
```

Keys depend on:

```java
equals()

hashCode()
```

Without overrides:

```java
map.get(new Student(1))
```

May fail.

---

# Immutable Keys

Best practice:

```text
Use immutable fields
for hash-based collections.
```

Bad:

```java
student.id = 100;
```

after insertion into HashMap.

Can break lookup.

---

# Common Interview Questions

## Q1

Why override hashCode when overriding equals?

Answer:

```text
HashMap/HashSet require
consistent hashing.
```

---

## Q2

Can equal objects have different hash codes?

```text
No
```

Violates contract.

---

## Q3

Can unequal objects have same hash code?

```text
Yes
```

Hash Collision.

---

## Q4

Who uses hashCode?

```java
HashMap

HashSet

LinkedHashMap

LinkedHashSet
```

---

## Q5

Who uses equals?

```text
Almost every collection
comparison operation
```

---

# equals vs hashCode

| Feature            | equals()        | hashCode()       |
| ------------------ | --------------- | ---------------- |
| Return Type        | boolean         | int              |
| Purpose            | Compare Objects | Generate Hash    |
| Used By            | Collections     | Hash Collections |
| Override Together? | Yes             | Yes              |

---

# Interview Favorites

### Compare References

```java
==
```

---

### Compare Contents

```java
equals()
```

---

### Generate Hash

```java
hashCode()
```

---

### Utility Methods

```java
Objects.equals()

Objects.hash()
```

---

### Hash-Based Collections

```java
HashMap

HashSet
```

---

# Quick Memory Trick

```text
hashCode()
    ↓
Find Bucket

equals()
    ↓
Find Exact Object
```

---

# One-Line Summary

```text
hashCode() narrows the search, equals() confirms the match.
```
