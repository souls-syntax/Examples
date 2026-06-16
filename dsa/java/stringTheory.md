# Java Strings: Memory, Initialization, and Behavior Theory

This is one of the most common Java interview topics because it tests understanding of:

* Heap Memory
* String Pool
* Immutability
* Reference vs Object Equality
* JVM Optimizations

---

# Why Strings Are Special

Strings are immutable.

```java
String s = "Hello";

s = s + " World";
```

The original `"Hello"` is not modified.

Instead:

1. Create a new String `"Hello World"`
2. Make `s` reference the new object
3. Old object becomes eligible for GC (if no references remain)

---

# String Pool (String Constant Pool)

The JVM maintains a special memory area called the **String Pool**.

Purpose:

* Avoid duplicate String objects
* Save memory
* Improve performance

Example:

```java
String a = "hello";
String b = "hello";
```

Memory:

```
String Pool
┌─────────┐
│ "hello" │
└─────────┘
   ↑   ↑
   a   b
```

Only one object exists.

---

# String Literal Initialization

```java
String a = "hello";
String b = "hello";
```

Check references:

```java
System.out.println(a == b);
```

Output:

```java
true
```

Because both point to the same pooled object.

---

# Using new String()

```java
String a = new String("hello");
String b = new String("hello");
```

Memory:

```
String Pool
┌─────────┐
│ "hello" │
└─────────┘

Heap
┌─────────┐
│ "hello" │ ← a
└─────────┘

┌─────────┐
│ "hello" │ ← b
└─────────┘
```

Three objects may exist:

* One pooled String
* Two heap Strings

Comparison:

```java
a == b
```

Output:

```java
false
```

Different heap objects.

---

# == vs equals()

## ==

Compares references.

```java
String a = "hello";
String b = "hello";

a == b
```

Output:

```java
true
```

Same reference.

---

## equals()

Compares contents.

```java
String a = new String("hello");
String b = new String("hello");

a.equals(b)
```

Output:

```java
true
```

Same characters.

---

# Common Interview Trap

```java
String a = "hello";
String b = new String("hello");

System.out.println(a == b);
```

Output:

```java
false
```

Reason:

* `a` points to pooled object
* `b` points to heap object

Different references.

---

# String Interning

`intern()` forces use of the pooled version.

```java
String a = new String("hello");

String b = a.intern();

String c = "hello";
```

```java
b == c
```

Output:

```java
true
```

Both reference pooled String.

---

# Compile-Time Concatenation

```java
String a = "Hello" + "World";

String b = "HelloWorld";
```

Compiler optimizes:

```java
a == b
```

Output:

```java
true
```

Both use the same pooled String.

---

# Runtime Concatenation

```java
String a = "Hello";

String b = a + "World";

String c = "HelloWorld";
```

```java
b == c
```

Output:

```java
false
```

Reason:

* Concatenation happens at runtime
* New String object created

Use:

```java
b.equals(c)
```

Output:

```java
true
```

---

# Final Variables Optimization

```java
final String a = "Hello";

String b = a + "World";

String c = "HelloWorld";
```

Output:

```java
b == c   // true
```

Reason:

Compiler knows `a` is constant and performs compile-time optimization.

---

# Immutability Example

```java
String s = "abc";

s.concat("def");

System.out.println(s);
```

Output:

```java
abc
```

Reason:

Returned String was ignored.

Correct:

```java
s = s.concat("def");
```

---

# Why Strings Are Immutable

Benefits:

### Security

```java
Database URL
File Paths
Network Connections
```

Cannot be modified unexpectedly.

---

### Thread Safety

Multiple threads can safely share String objects.

---

### String Pooling

Pooling only works reliably because Strings cannot change.

---

### HashMap Efficiency

String hash codes can be cached.

```java
HashMap<String, Integer>
```

Lookups become faster.

---

# Memory Comparison

## Literal

```java
String s = "hello";
```

Objects:

```
1 pooled object
```

---

## new String()

```java
String s = new String("hello");
```

Objects:

```
1 pooled object
1 heap object
```

---

# Frequently Asked Interview Questions

### Q1

```java
String a = "abc";
String b = "abc";

a == b ?
```

Answer:

```java
true
```

---

### Q2

```java
String a = new String("abc");
String b = new String("abc");

a == b ?
```

Answer:

```java
false
```

---

### Q3

```java
a.equals(b) ?
```

Answer:

```java
true
```

---

### Q4

```java
String a = "ab";
String b = "c";

String d = a + b;

String e = "abc";

d == e ?
```

Answer:

```java
false
```

Runtime concatenation.

---

### Q5

```java
String a = "abc";

String b = "a" + "bc";

a == b ?
```

Answer:

```java
true
```

Compile-time optimization.

---

# Rules to Remember

1. String literals go into the String Pool.
2. `new String()` always creates a new heap object.
3. `==` compares references.
4. `equals()` compares contents.
5. Strings are immutable.
6. Compile-time concatenation uses the pool.
7. Runtime concatenation creates new objects.
8. `intern()` returns the pooled version.
9. Prefer literals over `new String()`.
10. In interviews, when unsure, draw:

    * String Pool
    * Heap
    * References
