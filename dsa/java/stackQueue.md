# Java Stack, Queue & Deque Cheat Sheet

## Stack (LIFO)

**Last In, First Out**

```text
Push:  1 2 3

Top
 ↓
[3]
[2]
[1]

Pop -> 3
```

---

## Stack Using Deque (Recommended)

Java's `Stack` class is legacy.

Use:

```java
import java.util.Deque;
import java.util.ArrayDeque;

Deque<Integer> stack = new ArrayDeque<>();
```

### Operations

```java
stack.push(10);    // Add to top

stack.push(20);

stack.push(30);
```

```java
stack.pop();       // Remove top

stack.peek();      // View top
```

```java
stack.isEmpty();

stack.size();
```

---

## Stack Example

```java
Deque<Integer> stack = new ArrayDeque<>();

stack.push(1);
stack.push(2);
stack.push(3);

System.out.println(stack.pop());  // 3

System.out.println(stack.peek()); // 2
```

---

## Stack Complexity

| Operation | Complexity |
| --------- | ---------- |
| push      | O(1)       |
| pop       | O(1)       |
| peek      | O(1)       |

---

# Queue (FIFO)

**First In, First Out**

```text
Insert → [1][2][3] → Remove

Output:
1
2
3
```

---

## Queue Using LinkedList

```java
import java.util.Queue;
import java.util.LinkedList;

Queue<Integer> q = new LinkedList<>();
```

Or (usually faster):

```java
Queue<Integer> q = new ArrayDeque<>();
```

---

## Queue Operations

### Add Elements

```java
q.offer(10);

q.offer(20);

q.offer(30);
```

### Remove Elements

```java
q.poll();
```

### View Front

```java
q.peek();
```

### Other

```java
q.size();

q.isEmpty();
```

---

## Queue Example

```java
Queue<Integer> q = new ArrayDeque<>();

q.offer(1);
q.offer(2);
q.offer(3);

System.out.println(q.poll()); // 1

System.out.println(q.peek()); // 2
```

---

## Queue Complexity

| Operation | Complexity |
| --------- | ---------- |
| offer     | O(1)       |
| poll      | O(1)       |
| peek      | O(1)       |

---

# Deque (Double Ended Queue)

Can insert/remove from both ends.

```text
Front ← [1][2][3] → Back
```

---

## Create Deque

```java
import java.util.Deque;
import java.util.ArrayDeque;

Deque<Integer> dq = new ArrayDeque<>();
```

---

## Insert Operations

```java
dq.addFirst(10);

dq.addLast(20);
```

or

```java
dq.offerFirst(10);

dq.offerLast(20);
```

---

## Remove Operations

```java
dq.removeFirst();

dq.removeLast();
```

or

```java
dq.pollFirst();

dq.pollLast();
```

---

## View Elements

```java
dq.peekFirst();

dq.peekLast();
```

---

## Deque Example

```java
Deque<Integer> dq = new ArrayDeque<>();

dq.addFirst(10);

dq.addLast(20);

dq.addFirst(5);

System.out.println(dq);
// [5, 10, 20]

dq.removeLast();

System.out.println(dq);
// [5, 10]
```

---

# Queue vs Deque

## Queue

```java
Queue<Integer> q = new ArrayDeque<>();

q.offer(1);

q.poll();

q.peek();
```

Only one end used for insertion/removal.

---

## Deque

```java
Deque<Integer> dq = new ArrayDeque<>();

dq.addFirst(1);

dq.addLast(2);

dq.removeFirst();

dq.removeLast();
```

Both ends available.

---

# ArrayDeque

Most common implementation for:

* Stack
* Queue
* Deque

```java
Deque<Integer> dq = new ArrayDeque<>();
```

Advantages:

* Faster than Stack
* Faster than LinkedList in most cases
* No synchronization overhead

---

# Stack vs Queue vs Deque

| Structure | Order |
| --------- | ----- |
| Stack     | LIFO  |
| Queue     | FIFO  |
| Deque     | Both  |

---

# Common Interview Patterns

## Balanced Parentheses

```java
Deque<Character> stack = new ArrayDeque<>();
```

Operations:

```java
push()
pop()
peek()
```

Used in:

* Valid Parentheses
* Infix/Postfix Conversion
* Expression Evaluation

---

## BFS (Breadth First Search)

```java
Queue<Integer> q = new ArrayDeque<>();
```

Operations:

```java
offer()
poll()
```

Used in:

* Trees
* Graphs
* Shortest Path

---

## Sliding Window Maximum

```java
Deque<Integer> dq = new ArrayDeque<>();
```

Operations:

```java
addLast()
removeFirst()
removeLast()
```

Stores indices.

---

# Queue Method Pairs

| Throws Exception | Returns Special Value |
| ---------------- | --------------------- |
| add()            | offer()               |
| remove()         | poll()                |
| element()        | peek()                |

Preferred:

```java
offer()
poll()
peek()
```

Because they don't throw exceptions on empty structures.

---

# Important Notes

### Stack

```java
push()
pop()
peek()
```

LIFO

---

### Queue

```java
offer()
poll()
peek()
```

FIFO

---

### Deque

```java
addFirst()
addLast()

removeFirst()
removeLast()

peekFirst()
peekLast()
```

Both directions

---

# Quick Interview Snippets

```java
// Stack
Deque<Integer> stack = new ArrayDeque<>();

stack.push(x);
stack.pop();
stack.peek();
```

```java
// Queue
Queue<Integer> q = new ArrayDeque<>();

q.offer(x);
q.poll();
q.peek();
```

```java
// Deque
Deque<Integer> dq = new ArrayDeque<>();

dq.addFirst(x);
dq.addLast(x);

dq.removeFirst();
dq.removeLast();

dq.peekFirst();
dq.peekLast();
```

---

# Time Complexity

| Operation | Stack | Queue | Deque |
| --------- | ----- | ----- | ----- |
| Insert    | O(1)  | O(1)  | O(1)  |
| Remove    | O(1)  | O(1)  | O(1)  |
| Peek      | O(1)  | O(1)  | O(1)  |

All core operations are constant time.
