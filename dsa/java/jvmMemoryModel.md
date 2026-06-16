# Java JVM Memory Model Cheat Sheet

## JVM Memory Areas

```text
JVM Memory
│
├── Heap
├── Stack
├── Method Area
├── String Pool
├── PC Register
└── Native Method Stack
```

For interviews, focus on:

```text
Heap
Stack
Method Area
String Pool
Garbage Collection
```

---

# Stack Memory

Each thread gets its own stack.

Stores:

```text
Method Calls
Local Variables
References
```

Example:

```java
public static void main(String[] args) {

    int x = 10;

    String s = "Hello";

}
```

Stack:

```text
main()
 ├── x = 10
 └── reference s
```

---

# Heap Memory

Stores:

```text
Objects
Arrays
Instance Variables
```

Example:

```java
Student s =
    new Student();
```

Memory:

```text
Stack
 └── s (reference)

Heap
 └── Student Object
```

---

# Stack vs Heap

| Stack           | Heap       |
| --------------- | ---------- |
| Local Variables | Objects    |
| Thread Specific | Shared     |
| Fast            | Slower     |
| Auto Cleanup    | GC Cleanup |

---

# Method Area

Stores:

```text
Class Metadata
Methods
Static Variables
```

Example:

```java
class Test {

    static int count = 0;
}
```

Stored in:

```text
Method Area
```

---

# String Pool

Special area for String literals.

Example:

```java
String a = "hello";
String b = "hello";
```

Memory:

```text
String Pool

"hello"
   ↑
 a b
```

Only one object exists.

---

# String Literal

```java
String s = "Java";
```

Stored in:

```text
String Pool
```

---

# new String()

```java
String s =
    new String("Java");
```

Memory:

```text
String Pool
   "Java"

Heap
   "Java"
```

Two objects may exist.

---

# == vs equals()

```java
String a = "Java";
String b = "Java";

a == b
```

Output:

```text
true
```

Same pooled object.

---

```java
String a =
    new String("Java");

String b =
    new String("Java");

a == b
```

Output:

```text
false
```

Different heap objects.

---

# intern()

Returns pooled version.

```java
String a =
    new String("Java");

String b =
    a.intern();

String c = "Java";
```

```java
b == c
```

Output:

```text
true
```

---

# Object Creation

```java
Student s =
    new Student();
```

Steps:

```text
1. Memory allocated in Heap
2. Constructor executes
3. Reference returned
4. Stored in Stack
```

---

# Memory Example

```java
Student s1 =
    new Student();

Student s2 =
    s1;
```

Memory:

```text
Stack

s1 ─┐
    ▼
s2 ─┘

Heap
Student Object
```

One object.

Two references.

---

# Null Reference

```java
Student s =
    new Student();

s = null;
```

Object:

```text
Eligible for GC
```

If no references remain.

---

# Garbage Collection (GC)

Automatically removes unreachable objects.

Example:

```java
Student s =
    new Student();

s = null;
```

Object becomes:

```text
Garbage
```

GC may reclaim memory.

---

# Eligible for GC

```java
obj = null;
```

---

```java
obj1 = obj2;
```

Old object loses reference.

---

```java
method ends
```

Local references disappear.

---

# finalize()

Historically:

```java
protected void finalize()
```

Called before object destruction.

Modern Java:

```text
Avoid using
Deprecated
```

---

# Static Variables

Stored in:

```text
Method Area
```

Example:

```java
class Test {

    static int count;
}
```

Only one copy exists.

---

# Instance Variables

Stored inside object.

Example:

```java
class Student {

    int age;
}
```

Stored in:

```text
Heap
```

---

# Local Variables

Stored in:

```text
Stack
```

Example:

```java
void test() {

    int x = 10;
}
```

---

# Memory Allocation Example

```java
class Student {

    static int count;

    int age;
}

public static void main(
    String[] args) {

    Student s =
        new Student();

}
```

Memory:

```text
Method Area
 └── count

Stack
 └── s

Heap
 └── Student(age)
```

---

# Call Stack

Example:

```java
main()
  ↓
methodA()
  ↓
methodB()
```

Stack:

```text
Top
methodB()

methodA()

main()
Bottom
```

Method returns:

```text
Frame removed
```

---

# Stack Overflow

Infinite recursion:

```java
void test() {

    test();
}
```

Result:

```java
StackOverflowError
```

---

# Out Of Memory

Too many objects:

```java
while(true) {

    new Object();
}
```

Result:

```java
OutOfMemoryError
```

---

# Pass By Value

Java is always:

```text
Pass By Value
```

Important interview topic.

---

## Primitive

```java
int x = 10;
```

Value copied.

---

## Object Reference

```java
Student s =
    new Student();
```

Reference value copied.

Not object.

---

# Common Interview Questions

## Where are Objects Stored?

```text
Heap
```

---

## Where are Local Variables Stored?

```text
Stack
```

---

## Where are Static Variables Stored?

```text
Method Area
```

---

## Where are String Literals Stored?

```text
String Pool
```

---

## Why are Strings Immutable?

```text
Security
Thread Safety
String Pooling
HashMap Efficiency
```

---

## Who Cleans Heap Memory?

```text
Garbage Collector
```

---

## Can GC Be Forced?

```java
System.gc();
```

Only a request.

Not guaranteed.

---

# Interview Favorites

### Stack

```text
Method Calls
Local Variables
References
```

---

### Heap

```text
Objects
Arrays
Instance Variables
```

---

### Method Area

```text
Class Metadata
Methods
Static Variables
```

---

### String Pool

```text
String Literals
```

---

### GC

```text
Removes Unreachable Objects
```

---

# Quick Memory Trick

```text
Stack
    ↓
Execution

Heap
    ↓
Objects

Method Area
    ↓
Class Information

String Pool
    ↓
String Literals
```

---

# One-Line Summary

```text
Stack = Local Variables + References

Heap = Objects

Method Area = Classes + Static Data

String Pool = Shared String Literals

GC = Automatic Memory Cleanup
```
