# Dynamic Programming (DP) Fundamentals Handbook

## What is Dynamic Programming?

Dynamic Programming is an optimization technique used when:

```text
A Problem

Contains

Overlapping Subproblems

+

Optimal Substructure
```

---

# Simple Definition

Instead of solving the same subproblem repeatedly:

```text
Solve Once

Store Answer

Reuse Later
```

---

# Recognition

Think DP when you see:

```text
Count Ways

Maximum

Minimum

Longest

Shortest

Can We Reach?

Best Possible Answer
```

Keywords:

```text
Maximum

Minimum

Ways

Count

Longest

Optimal
```

---

# Why DP Exists

Example:

```text
Fib(5)

↓

Fib(4) + Fib(3)
```

---

Expands into:

```text
Fib(3)

Fib(2)

Fib(3)

Fib(2)

Fib(1)
```

Same problems repeated.

---

DP avoids recomputation.

---

# Two DP Requirements

## 1. Overlapping Subproblems

Same state appears multiple times.

Example:

```text
Fib(3)
```

computed repeatedly.

---

## 2. Optimal Substructure

Optimal answer can be built from:

```text
Optimal Smaller Answers
```

---

Example:

```text
Shortest Path

Best Previous Path
+
Current Edge
```

---

# DP Workflow

```text
State

↓

Transition

↓

Base Case

↓

Answer
```

Memorize this.

---

# Step 1: Define State

Most important step.

---

State means:

```text
What Information

Uniquely Defines

Current Problem?
```

---

Example:

```text
Fib(n)
```

State:

```cpp
n
```

---

Example:

```text
Grid Path
```

State:

```cpp
(row, col)
```

---

Example:

```text
LCS
```

State:

```cpp
(i, j)
```

---

# Step 2: Define Transition

How does current answer depend on smaller states?

---

Example:

```text
Fib(n)
```

Transition:

```cpp
dp[n]
=
dp[n-1]
+
dp[n-2]
```

---

Example:

```text
Climbing Stairs
```

Transition:

```cpp
dp[i]
=
dp[i-1]
+
dp[i-2]
```

---

# Step 3: Base Case

Smallest solvable problem.

---

Example:

```cpp
dp[0] = 0;

dp[1] = 1;
```

---

Without base case:

```text
Infinite Recursion
```

---

# Step 4: Build Answer

Compute larger states.

---

Eventually:

```cpp
dp[target]
```

contains answer.

---

# Memoization (Top Down)

## Idea

Use recursion.

Store results.

---

Template

```cpp
int solve(state) {

    if (base_case)
        return answer;

    if (memo[state] != -1)
        return memo[state];

    return memo[state] =
        transition;
}
```

---

# Example

```cpp
int fib(int n) {

    if (n <= 1)
        return n;

    if (dp[n] != -1)
        return dp[n];

    return dp[n] =
        fib(n-1)
        +
        fib(n-2);
}
```

---

# Tabulation (Bottom Up)

## Idea

Build answer iteratively.

---

Template

```cpp
dp[base] = value;

for (...) {

    dp[state] =
        transition;
}
```

---

Example

```cpp
dp[0] = 0;
dp[1] = 1;

for (int i = 2;
     i <= n;
     i++) {

    dp[i] =
        dp[i-1]
        +
        dp[i-2];
}
```

---

# Memoization vs Tabulation

| Memoization | Tabulation |
|------------|------------|
| Recursive | Iterative |
| Easier To Write | Faster |
| Uses Stack | No Stack |
| Solves Needed States | Solves All States |

---

# DP State Dimensions

## 1D DP

State:

```cpp
dp[i]
```

Examples:

```text
Fibonacci

Climbing Stairs

House Robber
```

---

## 2D DP

State:

```cpp
dp[i][j]
```

Examples:

```text
LCS

Edit Distance

Grid DP
```

---

## 3D DP

State:

```cpp
dp[i][j][k]
```

Used in:

```text
Advanced Problems
```

---

# Common DP Pattern

## Choice Pattern

Question:

```text
Take

or

Skip
```

---

Transition:

```cpp
dp[i]
=
max(
    take,
    skip
);
```

---

Examples:

```text
House Robber

Knapsack

LIS
```

---

# Common DP Pattern

## Count Ways

Transition:

```cpp
dp[i]
=
ways1
+
ways2
```

---

Examples:

```text
Climbing Stairs

Coin Change

Unique Paths
```

---

# Common DP Pattern

## Min / Max

Transition:

```cpp
dp[i]
=
min(...)
```

or

```cpp
dp[i]
=
max(...)
```

---

Examples:

```text
Minimum Path Sum

Knapsack

LIS
```

---

# Space Optimization

Observation:

Sometimes only previous states needed.

---

Example

```cpp
dp[i]
=
dp[i-1]
+
dp[i-2]
```

Need only:

```text
Previous Two Values
```

---

Space:

```text
O(n)

↓

O(1)
```

---

# Complexity Formula

General:

```text
Number Of States

×

Work Per State
```

---

Example

```cpp
dp[i]
```

States:

```text
n
```

Work:

```text
O(1)
```

Complexity:

```text
O(n)
```

---

# Most Important DP Questions

Always ask:

```text
What Is My State?
```

---

Then:

```text
How Does State Depend
On Smaller States?
```

---

Everything else follows.

---

# Common Problems

### Beginner

```text
Fibonacci

Climbing Stairs

House Robber
```

---

### Intermediate

```text
Knapsack

Coin Change

LIS

LCS
```

---

### Advanced

```text
Bitmask DP

Digit DP

Tree DP
```

---

# Common Mistakes

## Starting Coding Too Early

Always define:

```text
State
```

first.

---

## Wrong State

Most common DP bug.

---

Bad state:

```text
Missing Information
```

---

Good state:

```text
Fully Defines Problem
```

---

## Forgetting Base Cases

Leads to:

```text
Wrong Answers
```

or

```text
Infinite Recursion
```

---

## Using DP When Greedy Works

Not every optimization problem is DP.

---

# Recognition Cheat Sheet

If problem says:

```text
Maximum
```

Think:

```text
DP?
```

---

If problem says:

```text
Minimum
```

Think:

```text
DP?
```

---

If problem says:

```text
Count Ways
```

Think:

```text
DP
```

almost immediately.

---

If recursion causes:

```text
Repeated States
```

Think:

```text
Memoization
```

---

# DP Mental Model

```text
State

↓

Transition

↓

Base Case

↓

Answer
```

---

# Quick Memory Trick

```text
Recursion

+

Memoization

=

DP
```

and

```text
State

↓

Transition

↓

Base Case
```

---

# Connection To Other Patterns

```text
Recursion
    ↓
Memoization

Memoization
    ↓
DP

DP
    ↓
Knapsack

DP
    ↓
LIS

DP
    ↓
LCS

DP
    ↓
Tree DP
```

---

# One-Line Summary

```text
Dynamic Programming solves problems by storing answers to overlapping subproblems and building optimal solutions from smaller states.
```
