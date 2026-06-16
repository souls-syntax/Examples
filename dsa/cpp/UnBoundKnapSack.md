# Unbounded Knapsack Pattern Handbook

## What is Unbounded Knapsack?

Similar to:

```text
0/1 Knapsack
```

but:

```text
You Can Use

The Same Item

Unlimited Times
```

---

# Example

Items:

```text
Weight  Value

2       3

3       4

4       5
```

Capacity:

```text
8
```

---

Possible:

```text
Take Weight 2

Four Times
```

because reuse is allowed.

---

# 0/1 vs Unbounded

## 0/1 Knapsack

```text
Take Once

or

Skip
```

---

Example:

```text
Item A

Max Usage = 1
```

---

## Unbounded Knapsack

```text
Take

Again

Again

Again
```

Unlimited usage.

---

# Recognition

Use Unbounded Knapsack when you see:

```text
Unlimited Items

Infinite Supply

Repeat Usage

Cut Rod

Coin Change

Minimum Coins
```

Keywords:

```text
Unlimited

Infinite

Reuse

Repeat
```

---

# Core Idea

For every item:

```text
Take It

Again

or

Skip It
```

---

# State Definition

Most common:

```cpp
dp[i][cap]
```

Meaning:

```text
Maximum Value

Using First i Items

Capacity cap
```

---

# Transition

## Skip

```cpp
dp[i-1][cap]
```

---

## Take

Important:

Stay on same item.

```cpp
value[i]
+
dp[
    i
][
    cap-weight[i]
]
```

Notice:

```text
i

not

i-1
```

---

This allows reuse.

---

# Famous Transition

```cpp
dp[i][cap]
=
max(

skip,

take

)
```

---

Expanded:

```cpp
dp[i][cap]
=
max(

dp[i-1][cap],

value[i]
+
dp[i][
cap-weight[i]
]

)
```

---

# Recursive Form

```cpp
int solve(
    int i,
    int cap
)
```

---

Template

```cpp
int solve(
    int i,
    int cap
) {

    if (
        i == n
        ||
        cap == 0
    )
        return 0;

    int skip =
        solve(
            i+1,
            cap
        );

    int take = 0;

    if (
        weight[i]
        <= cap
    ) {

        take =
            value[i]
            +
            solve(
                i,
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

# Why Stay At Same Item?

0/1:

```text
Item Used

Move Forward
```

---

Unbounded:

```text
Item Used

Can Use Again
```

---

Therefore:

```cpp
solve(
    i,
    remaining
)
```

not:

```cpp
solve(
    i+1,
    remaining
)
```

---

# Bottom-Up DP

Template

```cpp
for (int i = 1;
     i <= n;
     i++) {

    for (int cap = 0;
         cap <= W;
         cap++) {

        dp[i][cap] =
            dp[i-1][cap];

        if (
            weight[i-1]
            <= cap
        ) {

            dp[i][cap] =
                max(

                dp[i][cap],

                value[i-1]
                +
                dp[i][
                    cap-weight[i-1]
                ]

                );
        }
    }
}
```

---

# Complexity

```text
Time:
O(NW)

Space:
O(NW)
```

---

# Space Optimization

Can reduce:

```text
O(NW)

↓

O(W)
```

---

# 1D DP Template

```cpp
vector<int>
dp(W+1, 0);

for (int i = 0;
     i < n;
     i++) {

    for (
        int cap =
        weight[i];

        cap <= W;

        cap++
    ) {

        dp[cap] =
            max(

            dp[cap],

            value[i]
            +
            dp[
                cap-weight[i]
            ]

            );
    }
}
```

---

# Most Important Difference

0/1:

```cpp
for (
    cap = W;
    cap >= weight[i];
    cap--
)
```

Reverse.

---

Unbounded:

```cpp
for (
    cap = weight[i];
    cap <= W;
    cap++
)
```

Forward.

---

Interview favorite.

---

# Why Forward Loop?

Need:

```text
Current Item

Available Again
```

during same iteration.

---

Forward loop enables reuse.

---

# Rod Cutting

Most classic unbounded problem.

---

Recognition:

```text
Cut Rod

Any Number Of Pieces
```

---

Equivalent:

```text
Length

=

Weight

Profit

=

Value
```

---

Use:

```text
Unbounded Knapsack
```

---

# Coin Change (Maximum Ways)

Recognition:

```text
Infinite Coins
```

---

Use:

```text
Unbounded Knapsack
```

---

# Minimum Coins

Recognition:

```text
Minimum Coins

To Form Amount
```

---

State:

```cpp
dp[amount]
```

---

Transition:

```cpp
dp[x]
=
min(
    dp[x],
    1 + dp[x-coin]
)
```

---

# Common Variations

## Maximum Profit

```text
Classic Unbounded Knapsack
```

---

## Minimum Coins

```text
Coin Change
```

---

## Count Ways

```text
Coin Change II
```

---

## Rod Cutting

```text
Cut Pieces Repeatedly
```

---

# Common Problems

### Easy

```text
Rod Cutting
```

---

### Medium

```text
Coin Change

Coin Change II

Minimum Coins
```

---

### Hard

```text
Integer Break

Perfect Squares
```

---

# Common Mistakes

## Using 0/1 Transition

Wrong:

```cpp
dp[i-1][...]
```

for take case.

---

Need:

```cpp
dp[i][...]
```

---

## Wrong Loop Direction

Unbounded:

```cpp
Forward
```

---

0/1:

```cpp
Backward
```

---

## Forgetting Reuse

Main difference.

Always ask:

```text
Can Item Be Used Again?
```

---

# Recognition Cheat Sheet

If problem says:

```text
Unlimited Supply
```

Think:

```text
Unbounded Knapsack
```

---

If problem says:

```text
Infinite Coins
```

Think:

```text
Coin Change
```

---

If problem says:

```text
Reuse Item
```

Think:

```text
Unbounded Knapsack
```

---

# 0/1 vs Unbounded Cheat Sheet

## 0/1

```text
Use Once
```

Transition:

```cpp
dp[i-1]
```

Loop:

```cpp
Backward
```

---

## Unbounded

```text
Use Infinite Times
```

Transition:

```cpp
dp[i]
```

Loop:

```cpp
Forward
```

---

# Quick Memory Trick

```text
0/1

↓

Take Once

↓

Backward Loop


Unbounded

↓

Reuse

↓

Forward Loop
```

---

# Connection To Other Patterns

```text
0/1 Knapsack
    ↓
Take Once

Unbounded Knapsack
    ↓
Take Infinite Times

Unbounded
    ↓
Coin Change

Unbounded
    ↓
Rod Cutting
```

---

# One-Line Summary

```text
Unbounded Knapsack is a DP pattern where each item can be used unlimited times to maximize or optimize a target value.
```
