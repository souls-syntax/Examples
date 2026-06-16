# Java Garbage Collection (GC) Cheat Sheet

## What is Garbage Collection?

Garbage Collection (GC) is the JVM's automatic memory management system.

Purpose:

```text id="i7r1ho"
Find Unused Objects
Free Heap Memory
Prevent Memory Leaks
```

Without GC:

```text id="j0xjzg"
Programmer manually frees memory
(C/C++)
```

With Java:

```text id="0o0w8f"
JVM handles memory cleanup
```

---

# What is Garbage?

An object becomes garbage when:

```text id="mttmrm"
No Reachable References Exist
```

Example:

```java id="z0nnmy"
Student s =
    new Student();

s = null;
```

Memory:

```text id="um2e11"
Heap
 └── Student Object

No references
```

Eligible for GC.

---

# Eligible vs Collected

Important interview distinction.

---

## Eligible for GC

```text id="lk26om"
Can be removed
```

---

## Collected by GC

```text id="wrhhf5"
Actually removed
```

Not immediate.

---

# Common Ways Objects Become Garbage

## Null Assignment

```java id="uw0uzd"
Student s =
    new Student();

s = null;
```

---

## Reassign Reference

```java id="k60b7t"
Student s1 =
    new Student();

s1 =
    new Student();
```

First object:

```text id="2jv84q"
Garbage
```

---

## Anonymous Object

```java id="s4y2jy"
new Student();
```

No reference stored.

Immediately eligible.

---

## Method Ends

```java id="w5m1hl"
void test() {

    Student s =
        new Student();

}
```

After method returns:

```text id="w0fx6o"
Reference disappears
```

Object may become garbage.

---

# Reachability

GC uses:

```text id="qjlwmq"
Reachability Analysis
```

Question:

```text id="2ppv52"
Can JVM still reach object?
```

If:

```text id="v3xt31"
No
```

Object is garbage.

---

# GC Roots

Reachability starts from:

```text id="thdxi8"
Local Variables
Active Threads
Static Variables
JNI References
```

These are:

```text id="s72j8o"
GC Roots
```

---

# Example

```java id="i2kqkn"
Student s =
    new Student();
```

Memory:

```text id="u5db1v"
Stack
 └── s

Heap
 └── Student
```

Reachable.

Not garbage.

---

## After

```java id="v3xyw7"
s = null;
```

Memory:

```text id="yrmyvx"
Heap
 └── Student
```

No root path.

Garbage.

---

# Heap Structure

Modern JVM divides heap into:

```text id="s98n8u"
Young Generation
Old Generation
Metaspace
```

---

# Young Generation

New objects created here.

Contains:

```text id="mn4d8j"
Eden
Survivor S0
Survivor S1
```

---

# Old Generation

Objects that survive many GCs.

Stored here.

---

# Metaspace

Stores:

```text id="gx0bks"
Class Metadata
Methods
Runtime Class Information
```

Replaced:

```text id="cmv2f9"
PermGen
```

(Java 8)

---

# Heap Layout

```text id="kg95ch"
Heap
│
├── Young Gen
│    ├── Eden
│    ├── S0
│    └── S1
│
└── Old Gen

Metaspace
(Outside Heap)
```

---

# Minor GC

Cleans:

```text id="hvc53u"
Young Generation
```

Fast.

Frequent.

---

# Major GC

Cleans:

```text id="rw6v7m"
Old Generation
```

Slower.

Less frequent.

---

# Full GC

Cleans:

```text id="g38hz8"
Entire Heap
```

Most expensive.

Avoid if possible.

---

# Object Lifecycle

```text id="w5ogyl"
Created
   ↓
Young Gen
   ↓
Survives GC
   ↓
Old Gen
   ↓
Becomes Garbage
   ↓
Collected
```

---

# System.gc()

Request GC.

```java id="ibw9vq"
System.gc();
```

Important:

```text id="zjlwm7"
Only a Request
Not Guaranteed
```

JVM may ignore it.

---

# finalize()

Old mechanism.

```java id="gkpc8r"
protected void finalize()
```

Called before object removal.

Example:

```java id="gz8pvw"
@Override
protected void finalize() {

}
```

---

# Modern Java

```text id="vjqav4"
Deprecated
Avoid Using
```

Not reliable.

---

# Why finalize() Is Bad

Problems:

```text id="n9pk6s"
Unpredictable

Slow

Can Resurrect Objects
```

---

# Memory Leak in Java

Java can still leak memory.

Common misconception:

```text id="fw7ob4"
GC ≠ No Memory Leaks
```

---

# Example

```java id="4n8t0v"
List<Student> students =
        new ArrayList<>();
```

Continuously:

```java id="vq19o6"
students.add(
    new Student()
);
```

References remain.

GC cannot clean.

Memory grows forever.

---

# Weak References

Normal reference:

```java id="3icv2f"
Student s =
    new Student();
```

Prevents GC.

---

Weak reference:

```java id="3zr5v4"
WeakReference<Student>
```

Allows GC.

Used in:

```text id="ibgvr0"
Caches
Memory-sensitive structures
```

---

# Strong vs Weak Reference

| Type   | Prevent GC? |
| ------ | ----------- |
| Strong | Yes         |
| Weak   | No          |

---

# OutOfMemoryError

Heap exhausted.

Example:

```java id="wpr24g"
while(true) {

    list.add(
        new Object()
    );
}
```

Result:

```java id="vfzv3f"
OutOfMemoryError
```

---

# StackOverflowError

Different from OOM.

Cause:

```java id="9hqhcg"
Infinite Recursion
```

Example:

```java id="b9b2nb"
void test() {

    test();
}
```

Result:

```java id="xvyjgu"
StackOverflowError
```

---

# GC Algorithms

Interview theory.

---

## Mark

Find reachable objects.

```text id="fh4cfd"
Reachable
Not Reachable
```

---

## Sweep

Remove garbage.

```text id="26fddk"
Delete Unreachable Objects
```

---

## Compact

Move objects together.

Reduces:

```text id="l86xmr"
Fragmentation
```

---

# Mark-Sweep-Compact

```text id="ynoqzk"
Mark
 ↓
Sweep
 ↓
Compact
```

Classic GC process.

---

# Stop-The-World (STW)

During some GC phases:

```text id="hl1pjz"
Application Threads Pause
```

Temporarily.

Called:

```text id="wqsvh5"
Stop-The-World
```

---

# Modern Collectors

## Serial GC

```text id="vwtgr2"
Single Thread
Simple
```

---

## Parallel GC

```text id="lqjlwm"
Multiple Threads
Throughput Focused
```

Default for many JVMs.

---

## G1 GC

```text id="swdp83"
Garbage First
```

Most common modern collector.

Goal:

```text id="j18ybk"
Predictable Pause Times
```

---

## ZGC

```text id="a2vvb7"
Very Low Pause
Large Heaps
```

Modern enterprise workloads.

---

# Common Interview Questions

## Q1

What is GC?

```text id="mjlwmg"
Automatic Memory Cleanup
```

---

## Q2

When does object become garbage?

```text id="90wxpj"
No Reachable References
```

---

## Q3

Can GC be forced?

```java id="w87hjf"
System.gc();
```

Answer:

```text id="wjlwmh"
No Guarantee
```

---

## Q4

Difference?

```text id="yzjlwm"
Eligible for GC
```

vs

```text id="jlwmx8"
Collected
```

Answer:

```text id="n6ud3l"
Eligible ≠ Immediately Removed
```

---

## Q5

What replaced PermGen?

```text id="z3n2h1"
Metaspace
```

(Java 8)

---

## Q6

Can Java have memory leaks?

```text id="xnbu8a"
Yes
```

Unused objects with active references.

---

## Q7

Why is finalize() discouraged?

```text id="l8fq8t"
Unpredictable
Slow
Deprecated
```

---

# Interview Favorites

### Automatic Cleanup

```text id="h1j2r3"
Garbage Collector
```

---

### Request GC

```java id="t8y4z7"
System.gc()
```

---

### New Objects

```text id="w3e5r6"
Young Generation
```

---

### Long-Lived Objects

```text id="v7c8x9"
Old Generation
```

---

### Class Metadata

```text id="p2q4s6"
Metaspace
```

---

### Heap Exhausted

```java id="a9b1c3"
OutOfMemoryError
```

---

### Infinite Recursion

```java id="d5e7f9"
StackOverflowError
```

---

### Modern Collector

```text id="g1gc22"
G1 GC
```

---

# Quick Memory Trick

```text id="mem001"
Reachable
    ↓
Alive

Unreachable
    ↓
Garbage

Garbage
    ↓
GC Candidate

GC
    ↓
Memory Reclaimed
```

---

# One-Line Summary

```text id="gcfinal"
Java Garbage Collection automatically reclaims heap memory by removing unreachable objects and helps prevent manual memory management errors.
```
