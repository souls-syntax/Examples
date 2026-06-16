
# Java 8 Features Cheat Sheet

Java 8 (2014) was one of the biggest Java releases ever.

Most interview questions focus on:

```text id="mjlwmw"
Lambda Expressions
Functional Interfaces
Method References
Streams
Optional
Default Methods
Date & Time API
```

---

# Why Java 8?

Before Java 8:

```java id="o6fj3n"
Collections.sort(
    list,
    new Comparator<Integer>() {

        @Override
        public int compare(
                Integer a,
                Integer b) {

            return a - b;
        }
    }
);
```

Verbose.

Java 8 introduced:

```java id="cnm9n2"
Collections.sort(
    list,
    (a, b) -> a - b
);
```

Cleaner and shorter.

---

# Lambda Expressions

Anonymous functions.

Syntax:

```java id="d5xq3l"
(parameters) -> expression
```

---

## Example

```java id="k9kkdg"
(a, b) -> a + b
```

Meaning:

```java id="0gc81y"
return a + b;
```

---

## No Parameters

```java id="yb1q2q"
() -> System.out.println("Hi");
```

---

## One Parameter

```java id="49kzfr"
x -> x * x
```

---

## Multiple Parameters

```java id="fajgn5"
(a, b) -> a + b
```

---

# Functional Interface

An interface with exactly:

```text id="ovm2a4"
One Abstract Method
```

---

## Example

```java id="5x2l6g"
interface Calculator {

    int add(int a, int b);
}
```

Lambda can implement it:

```java id="k3p5tu"
Calculator c =
    (a, b) -> a + b;
```

---

# @FunctionalInterface

Marks intended functional interfaces.

```java id="up8cga"
@FunctionalInterface
interface Test {

    void show();
}
```

Compiler checks validity.

---

# Common Functional Interfaces

Package:

```java id="kxz7bp"
java.util.function
```

---

## Predicate<T>

Input:

```java id="nv84l7"
T
```

Output:

```java id="rm1wlc"
boolean
```

Example:

```java id="b6r7d5"
Predicate<Integer> even =
    x -> x % 2 == 0;
```

---

## Function<T,R>

Input:

```java id="hh7f73"
T
```

Output:

```java id="jlwmv5"
R
```

Example:

```java id="c1jll7"
Function<Integer,Integer>
    square = x -> x * x;
```

---

## Consumer<T>

Input:

```java id="5avvvk"
T
```

Output:

```text id="g2b15w"
Nothing
```

Example:

```java id="fhhktx"
Consumer<String> print =
    s -> System.out.println(s);
```

---

## Supplier<T>

Input:

```text id="wzhq83"
Nothing
```

Output:

```java id="4tt27q"
T
```

Example:

```java id="w0mwbj"
Supplier<Integer> random =
    () -> 10;
```

---

# Method References

Shorter lambda syntax.

---

## Static Method

```java id="l0c4vt"
ClassName::method
```

Example:

```java id="udpx99"
Integer::parseInt
```

---

## Instance Method

```java id="6axhz3"
System.out::println
```

Equivalent:

```java id="jqymfi"
x -> System.out.println(x)
```

---

## Constructor Reference

```java id="k5ys0i"
Student::new
```

---

# Streams

A sequence of operations on data.

Pipeline:

```text id="6jl40g"
Source
 ↓
Filter
 ↓
Map
 ↓
Collect
```

---

## Create Stream

```java id="gnvnyn"
list.stream();
```

---

## Filter

```java id="70ut53"
list.stream()
    .filter(x -> x > 5)
    .toList();
```

---

## Map

```java id="kfbkhp"
list.stream()
    .map(x -> x * x)
    .toList();
```

---

## Sorted

```java id="uh4ysl"
list.stream()
    .sorted()
    .toList();
```

---

## Distinct

```java id="gq0m4w"
list.stream()
    .distinct()
    .toList();
```

---

## Count

```java id="m7xynf"
list.stream()
    .count();
```

---

## Reduce

Aggregate values.

```java id="1zcv9o"
int sum =
    list.stream()
        .reduce(
            0,
            (a, b) -> a + b
        );
```

---

## Collect

```java id="y8pr1t"
list.stream()
    .collect(
        Collectors.toList()
    );
```

---

# Parallel Streams

Use multiple CPU cores.

```java id="hxpt9v"
list.parallelStream();
```

---

# Optional

Container object.

Avoids:

```java id="pjwz1h"
NullPointerException
```

---

## Create

```java id="eimrx0"
Optional<String> opt =
    Optional.of("Java");
```

---

## Empty

```java id="9vfw2s"
Optional.empty();
```

---

## Nullable Value

```java id="8g90r8"
Optional.ofNullable(value);
```

---

## Check Presence

```java id="4s1w6m"
opt.isPresent();
```

---

## Get Value

```java id="q0f6lu"
opt.get();
```

⚠️ Can throw exception if empty.

---

## Safer

```java id="cqpjxk"
opt.orElse("Default");
```

---

Example:

```java id="zv3o17"
String name =
    opt.orElse("Unknown");
```

---

# Default Methods

Before Java 8:

Interfaces could only contain:

```java id="rjjs1g"
abstract methods
```

Java 8 added:

```java id="69lkdg"
default methods
```

---

Example:

```java id="v5v0qk"
interface Vehicle {

    default void start() {

        System.out.println("Start");
    }
}
```

---

# Static Methods in Interface

Java 8 allows:

```java id="vifgqp"
interface Test {

    static void show() {

    }
}
```

Call:

```java id="c3eg2i"
Test.show();
```

---

# Date & Time API

Package:

```java id="4jtgqq"
java.time
```

Introduced to replace:

```java id="whpsdn"
Date
Calendar
```

---

## Current Date

```java id="g6h1uj"
LocalDate.now();
```

---

## Current Time

```java id="04rb6f"
LocalTime.now();
```

---

## Date and Time

```java id="l7s2fo"
LocalDateTime.now();
```

---

## Specific Date

```java id="s7y3sv"
LocalDate.of(
    2025,
    1,
    1
);
```

---

# forEach()

```java id="0h16bq"
list.forEach(
    System.out::println
);
```

---

# Common Interview Questions

## Q1

What is a Lambda?

```text id="52ixq8"
Anonymous Function
```

---

## Q2

What is a Functional Interface?

```text id="0t90jb"
Exactly one abstract method
```

---

## Q3

Why Optional?

```text id="zhb6zh"
Avoid NullPointerException
```

---

## Q4

Difference?

```java id="7ey5l3"
stream()
```

vs

```java id="b4qsl5"
parallelStream()
```

Answer:

```text id="n9g0w6"
Sequential

Parallel
```

---

## Q5

Can interface have method body?

Before Java 8:

```text id="kqq6ya"
No
```

After Java 8:

```text id="kdb6mk"
Yes (default methods)
```

---

# Most Important Stream Methods

```java id="vpt68v"
filter()

map()

sorted()

distinct()

count()

reduce()

collect()
```

---

# Most Important Functional Interfaces

```java id="0i3uhh"
Predicate<T>

Function<T,R>

Consumer<T>

Supplier<T>
```

---

# Interview Favorites

### Lambda

```java id="cx5cly"
(a, b) -> a + b
```

---

### Method Reference

```java id="r6gykn"
System.out::println
```

---

### Stream

```java id="yjqlx5"
list.stream()
```

---

### Optional

```java id="nkpn5g"
Optional<T>
```

---

### Default Method

```java id="s9y52u"
default void show()
```

---

### Functional Interface

```java id="zvl4t8"
One Abstract Method
```

---

# Java 8 Summary

```text id="s9g8ei"
Lambda
    ↓
Short Functions

Functional Interface
    ↓
Lambda Target

Method Reference
    ↓
Shorter Lambda

Streams
    ↓
Data Processing Pipeline

Optional
    ↓
Avoid Null Checks

Default Methods
    ↓
Interface Evolution
```

---

# One-Line Summary

```text id="r31y9z"
Java 8 introduced functional programming concepts into Java through Lambdas, Streams, Method References, and Optional.
```
