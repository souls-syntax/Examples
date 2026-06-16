# 0/1 Knapsack Pattern Handbook

## What is 0/1 Knapsack?

You are given:

```text
N Items
```

Each item has:

```text
Weight

Value
```

You have:

```text
Capacity W
```

Goal:

```text
Maximize Total Value

Without Exceeding Capacity
```

---

# Why "0/1"?

For every item:

```text
Take It

or

Don't Take It
```

Only once.

---

Not:

```text
Take Multiple Times
```

That's:

```text
Unbounded Knapsack
```

---

# Example

Items:

```text
Weight  Value

1       10

3       40

4       50

5       70
```

Capacity:

```text
8
```

Find:

```text
Maximum Value
```

---

# Recognition

Use 0/1 Knapsack when you see:

```text
Take Or Skip

Subset Selection

Limited Choices

Maximum Profit

Capacity Constraint

Weight Constraint

Budget Constraint
```

Keywords:

```text
Choose Items

Maximum Value

Capacity

Weight
```

---

# Core Idea

For each item:

```text
Take

or

Skip
```

---

Decision Tree

```text
Item 1

Take
 \
  \
Skip
```

Repeated for all items.

---

# State Definition

Most common state:

```cpp
dp[i][w]
```

Meaning:

```text
Maximum Value

Using First i Items

With Capacity w
```

---

# Transition

## Skip Item

```cpp
dp[i-1][w]
```

---

## Take Item

Possible only if:

```text
weight[i] <= w
```

---

Value:

```cpp
value[i]
+
dp[i-1][
    w-weight[i]
]
```

---

# Famous Transition

```cpp
dp[i][w]
=
max(

    skip,

    take

)
```

---

More explicitly:

```cpp
dp[i][w]
=
max(

dp[i-1][w],

value[i]
+
dp[i-1][
w-weight[i]
]

)
```

---

# Recursive Form

```cpp
solve(i, cap)
```

Meaning:

```text
Best Answer

Starting From Item i

Remaining Capacity cap
```

---

Template

```cpp
int solve(
    int i,
    int cap
) {

    if (i == n)
        return 0;

    int skip =
        solve(
            i+1,
            cap
        );

    int take = 0;

    if (weight[i]
        <= cap) {

        take =
            value[i]
            +
            solve(
                i+1,
                cap-weight[i]
            );
    }

    return max(
        take,
        skip
    );
}
```

---

# Memoization

Template

```cpp
int solve(
    int i,
    int cap
) {

    if (i == n)
        return 0;

    if (dp[i][cap]
        != -1)

        return dp[i][cap];

    ...
}
```

---

# Bottom-Up DP

State:

```cpp
dp[i][w]
```

---

Template

```cpp
for (int i = 1;
     i <= n;
     i++) {

    for (int w = 0;
         w <= W;
         w++) {

        dp[i][w] =
            dp[i-1][w];

        if (
            weight[i-1]
            <= w
        ) {

            dp[i][w] =
                max(

                dp[i][w],

                value[i-1]
                +
                dp[
                  i-1
                ][
                  w-weight[i-1]
                ]

                );
        }
    }
}
```

---

# Complexity

States:

```text
N × W
```

---

Work per state:

```text
O(1)
```

---

Complexity:

```text
O(NW)
```

---

Space:

```text
O(NW)
```

---

# Space Optimization

Observation:

```text
Current Row

Uses

Previous Row
```

only.

---

Can reduce:

```text
O(NW)

↓

O(W)
```

---

# 1D Knapsack

Template

```cpp
vector<int>
dp(W+1, 0);

for (int i = 0;
     i < n;
     i++) {

    for (
        int w = W;
        w >= weight[i];
        w--
    ) {

        dp[w] =
            max(

            dp[w],

            value[i]
            +
            dp[
                w-weight[i]
            ]

            );
    }
}
```

---

# Why Reverse Loop?

Most important interview question.

---

Need:

```text
Use Item Once
```

---

Reverse iteration prevents:

```text
Reusing Same Item
```

---

# Common Variations

## Subset Sum

Question:

```text
Can We Reach Sum X?
```

---

State:

```cpp
bool dp[i][sum]
```

---

Transition:

```text
Take

Skip
```

---

# Partition Equal Subset Sum

Recognition:

```text
Split Array

Equal Sum
```

---

Convert to:

```text
Subset Sum
```

---

# Target Sum

Recognition:

```text
+ / - Signs
```

---

Can be transformed into:

```text
Knapsack
```

---

# Count Subsets

Instead of:

```text
Maximum Value
```

Need:

```text
Number Of Ways
```

---

Transition:

```cpp
dp +=
```

instead of:

```cpp
max(...)
```

---

# Common Problems

### Easy

```text
Subset Sum

Target Sum
```

---

### Medium

```text
Partition Equal Subset Sum

Last Stone Weight II

Count Subsets
```

---

### Hard

```text
Multi Constraint Knapsack

Grouped Knapsack
```

---

# Common Mistakes

## Wrong State

State must include:

```text
Item Index

Capacity
```

---

## Wrong Loop Direction

For 0/1 Knapsack:

```cpp
for (
    w = W;
    w >= weight[i];
    w--
)
```

---

Reverse.

---

## Forgetting Take/Skip Pattern

Most important observation:

```text
Take

or

Don't Take
```

---

## Confusing With Unbounded Knapsack

0/1:

```text
Use Once
```

---

Unbounded:

```text
Use Infinite Times
```

---

# Recognition Cheat Sheet

If problem says:

```text
Choose Items
```

Think:

```text
Knapsack
```

---

If problem says:

```text
Capacity Constraint
```

Think:

```text
Knapsack
```

---

If problem says:

```text
Take Or Skip
```

Think:

```text
0/1 Knapsack
```

---

If problem says:

```text
Subset
```

Think:

```text
Knapsack Family
```

---

# Quick Memory Trick

```text
Item

↓

Take

or

Skip

↓

max(...)
```

---

# Connection To Other Patterns

```text
Recursion
    ↓
Take / Skip

Take / Skip
    ↓
Knapsack

Knapsack
    ↓
Subset Sum

Knapsack
    ↓
Target Sum

Knapsack
    ↓
Partition Problems
```

---

# One-Line Summary

```text
0/1 Knapsack is the classic DP pattern where each item can either be taken once or skipped, and the goal is to optimize value under constraints.
```
