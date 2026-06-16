# Java Multithreading Cheat Sheet

## What is a Process?

A process is an independent program in execution.

Examples:

```text
Chrome
VS Code
Spotify
Java Application
```

Each process has:

```text
Memory
Resources
Threads
```

---

# What is a Thread?

A thread is the smallest unit of execution inside a process.

Example:

```text
Java Application (Process)
│
├── Main Thread
├── Worker Thread
└── Background Thread
```

---

# Process vs Thread

| Process             | Thread            |
| ------------------- | ----------------- |
| Independent         | Part of process   |
| Own memory          | Shared memory     |
| Heavyweight         | Lightweight       |
| Slower creation     | Faster creation   |
| Expensive switching | Cheaper switching |

---

# Why Multithreading?

Allows multiple tasks to execute concurrently.

Example:

```text
Download File
Play Music
Update UI
```

at the same time.

Benefits:

```text
Responsiveness
Better CPU Utilization
Parallelism
```

---

# Creating Threads

## Method 1: Extend Thread

```java
class MyThread extends Thread {

    @Override
    public void run() {

    }
}
```

Start:

```java
MyThread t = new MyThread();

t.start();
```

---

## Method 2: Implement Runnable (Preferred)

```java
class Task implements Runnable {

    @Override
    public void run() {

    }
}
```

Start:

```java
Thread t =
    new Thread(new Task());

t.start();
```

---

# Why Runnable Preferred?

Java supports:

```text
Single Inheritance
```

If you extend Thread:

```java
class A extends Thread
```

You cannot extend another class.

Runnable avoids this limitation.

---

# start() vs run()

## Correct

```java
thread.start();
```

Creates new thread.

---

## Wrong

```java
thread.run();
```

Runs on current thread.

No new thread created.

---

# Thread Lifecycle

```text
NEW
 ↓
RUNNABLE
 ↓
RUNNING
 ↓
BLOCKED / WAITING
 ↓
RUNNABLE
 ↓
TERMINATED
```

---

# NEW

```java
Thread t =
    new Thread();
```

Created but not started.

---

# RUNNABLE

```java
t.start();
```

Ready to execute.

---

# RUNNING

CPU executing thread.

---

# BLOCKED / WAITING

Examples:

```java
sleep()

join()

I/O
```

---

# TERMINATED

Thread finished execution.

---

# Sleep

Pause thread.

```java
Thread.sleep(1000);
```

Meaning:

```text
1 second
```

Throws:

```java
InterruptedException
```

---

# join()

Wait for another thread.

```java
t.join();
```

Meaning:

```text
Current thread waits
until t finishes
```

---

# Thread Priority

Range:

```text
1 → 10
```

Constants:

```java
Thread.MIN_PRIORITY

Thread.NORM_PRIORITY

Thread.MAX_PRIORITY
```

Set:

```java
t.setPriority(10);
```

⚠️ Only a hint to JVM.

---

# Synchronization

Most important interview topic.

Used to prevent:

```text
Race Conditions
```

---

# Race Condition

Multiple threads modify shared data.

Example:

```java
count++;
```

Looks simple but actually:

```text
Read
Modify
Write
```

Multiple threads can interfere.

Result:

```text
Wrong Output
```

---

# synchronized Method

```java
public synchronized
void increment() {

    count++;
}
```

Only one thread enters at a time.

---

# synchronized Block

```java
synchronized(lock) {

    count++;
}
```

Preferred because lock scope is smaller.

---

# Intrinsic Lock (Monitor)

Every Java object has a monitor lock.

```java
synchronized(obj) {

}
```

Thread must acquire lock first.

---

# Deadlock

Two threads waiting forever.

Example:

```text
Thread A
holds Lock1
waiting Lock2

Thread B
holds Lock2
waiting Lock1
```

Neither can continue.

---

# Deadlock Conditions

```text
Mutual Exclusion

Hold and Wait

No Preemption

Circular Wait
```

All four must exist.

---

# volatile

Ensures visibility.

Without volatile:

```java
boolean running = true;
```

One thread may not see updates.

---

With:

```java
volatile boolean running;
```

All threads see latest value.

---

# volatile vs synchronized

| volatile     | synchronized                  |
| ------------ | ----------------------------- |
| Visibility   | Visibility + Mutual Exclusion |
| Lightweight  | Heavier                       |
| No Locking   | Uses Lock                     |
| No Atomicity | Atomic Section                |

---

# Atomic Operations

Package:

```java
java.util.concurrent.atomic
```

Example:

```java
AtomicInteger count =
    new AtomicInteger();
```

Increment:

```java
count.incrementAndGet();
```

Thread-safe without synchronized.

---

# Executor Framework

Modern thread management.

Instead of:

```java
new Thread(...)
```

Use:

```java
ExecutorService
```

---

# Create Thread Pool

```java
ExecutorService executor =
    Executors.newFixedThreadPool(4);
```

---

# Submit Task

```java
executor.submit(task);
```

---

# Shutdown

```java
executor.shutdown();
```

---

# Why Thread Pool?

Avoid expensive thread creation.

Benefits:

```text
Performance
Reuse
Control
```

---

# Runnable vs Callable

## Runnable

```java
void run()
```

Returns:

```text
Nothing
```

Cannot throw checked exceptions.

---

## Callable

```java
V call()
```

Returns:

```text
Value
```

Can throw exceptions.

---

# Example

```java
Callable<Integer> task =
    () -> 42;
```

Submit:

```java
Future<Integer> future =
    executor.submit(task);
```

Get result:

```java
future.get();
```

---

# Future

Represents result available later.

```java
Future<Integer> future;
```

Retrieve:

```java
future.get();
```

May block until completion.

---

# Producer Consumer Problem

Classic interview problem.

Common tools:

```java
BlockingQueue

wait()

notify()

notifyAll()
```

---

# wait()

Thread releases lock and waits.

```java
obj.wait();
```

Must be inside:

```java
synchronized
```

---

# notify()

Wake one waiting thread.

```java
obj.notify();
```

---

# notifyAll()

Wake all waiting threads.

```java
obj.notifyAll();
```

---

# Thread-Safe Collections

Examples:

```java
ConcurrentHashMap

CopyOnWriteArrayList

BlockingQueue
```

Used in concurrent environments.

---

# Common Interview Questions

## Q1

Difference?

```java
start()
```

vs

```java
run()
```

Answer:

```text
start() creates thread

run() executes normally
```

---

## Q2

Runnable vs Thread?

Answer:

```text
Runnable preferred

Supports inheritance
```

---

## Q3

Purpose of synchronized?

```text
Prevent Race Conditions
```

---

## Q4

Purpose of volatile?

```text
Visibility Between Threads
```

---

## Q5

Can volatile replace synchronized?

```text
No
```

Because volatile does not provide:

```text
Mutual Exclusion
Atomicity
```

---

## Q6

Deadlock?

```text
Threads waiting forever
for each other's locks
```

---

## Q7

Why ExecutorService?

```text
Thread Pool Management
```

---

# Interview Favorites

### Create Thread

```java
Runnable
Thread
```

---

### Start Thread

```java
start()
```

---

### Pause Thread

```java
sleep()
```

---

### Wait for Thread

```java
join()
```

---

### Thread Safety

```java
synchronized
```

---

### Visibility

```java
volatile
```

---

### Modern Thread Management

```java
ExecutorService
```

---

### Return Result

```java
Callable
Future
```

---

### Atomic Counter

```java
AtomicInteger
```

---

### Concurrent Map

```java
ConcurrentHashMap
```

---

# Quick Memory Trick

```text
Thread
    ↓
Execution Unit

synchronized
    ↓
One Thread At A Time

volatile
    ↓
Latest Value Visible

ExecutorService
    ↓
Thread Pool

Callable
    ↓
Returns Result

Future
    ↓
Result Later
```

---

# One-Line Summary

```text
Multithreading allows multiple threads to execute concurrently while synchronization mechanisms ensure safe access to shared resources.
```
