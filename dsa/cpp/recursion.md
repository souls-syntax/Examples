# Recursion Pattern Handbook

## What is Recursion?

Recursion is when a function calls itself to solve a smaller version of the same problem.

```text
Problem(n)
    ↓
Problem(n-1)
    ↓
Problem(n-2)
```

---

## Core Components

Every recursive solution needs:

### 1. Base Case

Stops recursion.

```cpp
if (condition)
    return;
```

---

### 2. Recursive Case

Moves toward the base case.

```cpp
solve(smaller_problem);
```

---

## Generic Template

```cpp
ReturnType solve(State) {

    // Base Case
    if (base_condition)
        return answer;

    // Recursive Step
    return combine(
        solve(smaller_state)
    );
}
```

---

## Mental Model

Don't think:

"How does recursion work?"

Think:

```text
Assume smaller problem is already solved.
```

Then solve the current problem using that result.

---

## Common Recursion Patterns

### 1. Linear Recursion

One recursive call.

```cpp
solve(n) {
    solve(n - 1);
}
```

Example:

- Factorial
- Sum of array
- Print numbers

Complexity:

```text
Time: O(n)
Space: O(n)
```

---

### 2. Binary Recursion

Two recursive calls.

```cpp
solve(n) {

    solve(n - 1);

    solve(n - 2);
}
```

Example:

- Fibonacci
- Many DP problems

Complexity:

```text
Usually Exponential
```

---

### 3. Divide & Conquer

Split into multiple independent parts.

```cpp
solve(left);

solve(right);

combine();
```

Examples:

- Merge Sort
- Quick Sort
- Binary Search

---

## Recursive Thinking

Example:

### Sum of Array

Instead of:

```text
How do I add all numbers?
```

Think:

```text
sum(i)
=
arr[i] + sum(i+1)
```

---

## Call Stack

Recursion uses stack memory.

Example:

```cpp
solve(3);
```

Stack:

```text
solve(3)
solve(2)
solve(1)
solve(0)
```

Returns in reverse order.

---

## Dry Run Example

```cpp
int fact(int n) {

    if (n == 1)
        return 1;

    return n * fact(n - 1);
}
```

For:

```cpp
fact(4)
```

Execution:

```text
4 * fact(3)

4 * 3 * fact(2)

4 * 3 * 2 * fact(1)

4 * 3 * 2 * 1
```

Answer:

```text
24
```

---

## Complexity Analysis

### Rule

```text
Work Per Call
×
Number Of Calls
```

---

Example:

```cpp
fact(n)
```

Calls:

```text
n
```

Complexity:

```text
O(n)
```

---

Example:

```cpp
fib(n)
```

Calls:

```text
≈ 2^n
```

Complexity:

```text
O(2^n)
```

---

## Common Recursive Templates

### Process Then Recurse

```cpp
void solve(int n) {

    if (n == 0)
        return;

    process(n);

    solve(n - 1);
}
```

---

### Recurse Then Process

```cpp
void solve(int n) {

    if (n == 0)
        return;

    solve(n - 1);

    process(n);
}
```

Used for:

```text
Reverse Printing
Postorder Traversal
```

---

### Multiple Recursive Calls

```cpp
void solve(State s) {

    if (base_case)
        return;

    solve(choice1);

    solve(choice2);
}
```

Used for:

```text
Backtracking
DFS
Decision Trees
```

---

## Recognition Checklist

Think recursion when you hear:

```text
Generate all possibilities

Explore every path

Try all choices

Tree traversal

Graph traversal

Subsets

Permutations

Combinations
```

---

## Common Problems

### Easy

```text
Factorial

Power

Sum of Digits

Reverse String
```

---

### Medium

```text
Subsets

Permutations

N Queens

Tree Traversals
```

---

### Advanced

```text
DFS

Backtracking

Tree DP

Memoization
```

---

## Common Mistakes

### Missing Base Case

```cpp
solve(n) {
    solve(n - 1);
}
```

Result:

```text
Stack Overflow
```

---

### Wrong Base Case

Most common recursion bug.

Always define:

```text
When does recursion stop?
```

before coding.

---

### Problem Doesn't Shrink

Bad:

```cpp
solve(n) {

    solve(n);
}
```

Infinite recursion.

---

### Modifying Shared State Incorrectly

Very common in:

```text
Backtracking

DFS

Tree Problems
```

---

## Recursion vs Iteration

| Recursion | Iteration |
|------------|------------|
| Uses Stack | Uses Loop |
| Cleaner | Faster |
| Easier for Trees | Better Memory |
| Natural for DFS | Natural for Arrays |

---

## Interview Favorites

### Factorial

```cpp
fact(n)
```

---

### Fibonacci

```cpp
fib(n)
```

---

### Tree Traversal

```cpp
dfs(node)
```

---

### Generate All Possibilities

```cpp
Backtracking
```

---

### Repeated States

```cpp
Memoization
```

---

## Connection To Other Patterns

```text
Recursion
    ↓
Backtracking

Recursion
    ↓
DFS

Recursion
    ↓
Tree Traversal

Recursion
    ↓
Memoization

Memoization
    ↓
DP
```

---

## Quick Memory Trick

```text
Base Case
    ↓
Stop

Recursive Call
    ↓
Shrink

Return
    ↓
Combine
```

---

## One-Line Summary

```text
Recursion solves a problem by reducing it to smaller instances of the same problem until a base case is reached.
```
