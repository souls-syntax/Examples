
# Java Generics Cheat Sheet

## What are Generics?

Generics allow classes, interfaces, and methods to work with **types as parameters**.

Instead of:

```java id="1fsh72"
ArrayList list = new ArrayList();
```

Use:

```java id="t85zhl"
ArrayList<Integer> list =
        new ArrayList<>();
```

Benefits:

```text id="xq1jpn"
Type Safety
Compile-Time Checking
No Explicit Casting
Reusable Code
```

---

# Why Generics?

Before Java 5:

```java id="6lk1je"
ArrayList list =
        new ArrayList();

list.add("Hello");

list.add(10);
```

Problem:

```text id="cz2ub8"
Mixed Types
Runtime Errors
```

Need casting:

```java id="04c5i0"
String s =
    (String) list.get(0);
```

Generics solve this.

---

# Generic Collection

```java id="e0l6f6"
ArrayList<String> names =
        new ArrayList<>();
```

Only Strings allowed.

```java id="a1z5jt"
names.add("Alice");
```

Valid.

---

```java id="gk08ua"
names.add(10);
```

Compile Error.

---

# Common Generic Collections

```java id="r0vwuj"
ArrayList<Integer>

HashSet<String>

HashMap<String,Integer>

TreeMap<Integer,String>

PriorityQueue<Double>
```

---

# Generic Class

```java id="w9zvja"
class Box<T> {

    T value;
}
```

Usage:

```java id="w4cfzv"
Box<Integer> box =
        new Box<>();
```

---

# T Meaning

Convention:

```text id="x07s26"
T → Type

E → Element

K → Key

V → Value

N → Number
```

Not keywords.

Just naming conventions.

---

# Generic Class Example

```java id="xjlwmn"
class Box<T> {

    private T value;

    public void set(T value) {

        this.value = value;
    }

    public T get() {

        return value;
    }
}
```

Usage:

```java id="v6tl8q"
Box<String> box =
        new Box<>();
```

---

# Multiple Type Parameters

```java id="h3xdri"
class Pair<K, V> {

    K key;

    V value;
}
```

Usage:

```java id="v40d2x"
Pair<Integer,String> p =
        new Pair<>();
```

---

# Generic Methods

Generic at method level.

```java id="b4ecvz"
public static <T>
void print(T value) {

    System.out.println(value);
}
```

Usage:

```java id="z5u0uo"
print(10);

print("Java");

print(3.14);
```

---

# Bounded Generics

Restrict allowed types.

---

## Upper Bound

```java id="b04o7u"
<T extends Number>
```

Meaning:

```text id="r8lh3v"
Number
Integer
Double
Float
Long
```

Allowed.

---

Example:

```java id="88jngk"
class Calculator<
        T extends Number> {

}
```

---

# Why Use Bounds?

Without bound:

```java id="xz3rvl"
<T>
```

Could be:

```java id="nj8x5m"
String

Student

Car
```

Not always valid.

Bounds enforce constraints.

---

# Wildcards

Represent unknown type.

```java id="vjlwmf"
?
```

---

## Unbounded Wildcard

```java id="mhf1eg"
List<?>
```

Means:

```text id="lb0n92"
List of anything
```

Examples:

```java id="5syb1q"
List<Integer>

List<String>

List<Double>
```

All valid.

---

# Upper Bounded Wildcard

```java id="nlvw1l"
List<? extends Number>
```

Accepts:

```java id="13e36r"
List<Integer>

List<Double>

List<Float>
```

---

# Lower Bounded Wildcard

```java id="gxwr6v"
List<? super Integer>
```

Accepts:

```java id="8h50zn"
List<Integer>

List<Number>

List<Object>
```

---

# PECS Rule

Most famous generics interview question.

```text id="4hcyma"
Producer Extends

Consumer Super
```

---

## Producer

Reading values.

Use:

```java id="6n5lxj"
? extends T
```

---

## Consumer

Writing values.

Use:

```java id="qyf7gu"
? super T
```

---

# Example

```java id="6vz2an"
List<? extends Number>
```

Read safely:

```java id="8ye8ce"
Number n =
    list.get(0);
```

---

Cannot safely add:

```java id="2u55z4"
list.add(10);
```

Compile Error.

---

# Type Erasure

Most important theory topic.

Generics exist only at:

```text id="h05bkw"
Compile Time
```

After compilation:

```java id="lwyuxu"
ArrayList<Integer>
```

becomes:

```java id="10bfly"
ArrayList
```

Type information removed.

Called:

```text id="x8htx7"
Type Erasure
```

---

# Why Type Erasure?

Backwards compatibility.

Old Java code still works.

---

# Consequences of Type Erasure

Cannot do:

```java id="ydcbp4"
new T();
```

Compile Error.

---

Cannot do:

```java id="3h5k3k"
T.class
```

Compile Error.

---

Cannot create:

```java id="p7j5x8"
new T[10];
```

Compile Error.

---

# Generic Arrays

Invalid:

```java id="rk3dy6"
new T[10];
```

Because of type erasure.

---

Usually use:

```java id="iyencl"
ArrayList<T>
```

instead.

---

# Generic Interfaces

```java id="9o4c38"
interface Repository<T> {

    void save(T obj);
}
```

Implementation:

```java id="dq9i1e"
class UserRepo
        implements Repository<User> {

}
```

---

# Comparable Uses Generics

```java id="t3g1g0"
class Student
implements Comparable<Student>
```

`Student` compared with `Student`.

---

# Comparator Uses Generics

```java id="xjjyxh"
Comparator<Student>
```

---

# Common Interview Questions

## Q1

Why use Generics?

```text id="3pq13y"
Type Safety
No Casting
Reusable Code
```

---

## Q2

What is Type Erasure?

```text id="z7th61"
Generic information removed
after compilation.
```

---

## Q3

Difference?

```java id="j2h47v"
<T>
```

vs

```java id="89cr2k"
?
```

Answer:

```text id="h5n84w"
T = Named Type Parameter

? = Unknown Type
```

---

## Q4

What does

```java id="0lprml"
<? extends Number>
```

mean?

Answer:

```text id="u1lsq4"
Number or subclass of Number
```

---

## Q5

What does

```java id="yw3srj"
<? super Integer>
```

mean?

Answer:

```text id="7vgw5q"
Integer or parent of Integer
```

---

# Most Common Generic Types

```java id="e6vt89"
ArrayList<Integer>

HashSet<String>

HashMap<String,Integer>

TreeMap<Integer,String>

PriorityQueue<Student>

Comparable<Student>

Comparator<Student>
```

---

# Interview Favorites

### Type Parameter

```java id="a8u5g0"
<T>
```

---

### Multiple Types

```java id="42zizw"
<K, V>
```

---

### Unknown Type

```java id="k4juzc"
?
```

---

### Upper Bound

```java id="p4v53n"
<? extends Number>
```

---

### Lower Bound

```java id="9w7f65"
<? super Integer>
```

---

### Type Erasure

```text id="5m9k0z"
Compile Time Only
```

---

# Quick Memory Trick

```text id="h2pwns"
<T>
    ↓
Named Type

?
    ↓
Unknown Type

extends
    ↓
Read

super
    ↓
Write
```

---

# One-Line Summary

```text id="8u9nzt"
Generics provide compile-time type safety and eliminate unnecessary casting.
```
