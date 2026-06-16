# Monotonic Stack Pattern Handbook

## What is a Monotonic Stack?

A Monotonic Stack is a stack that is always maintained in:

```text
Increasing Order
```

or

```text
Decreasing Order
```

while processing elements.

---

# Why Use It?

Without Monotonic Stack:

```text
For Every Element

Search Left/Right

O(n²)
```

With Monotonic Stack:

```text
Push Once

Pop Once

O(n)
```

---

# Recognition

Use Monotonic Stack when you see:

```text
Next Greater Element

Next Smaller Element

Previous Greater Element

Previous Smaller Element

Nearest Greater

Nearest Smaller

Stock Span

Histogram

Subarray Minimums

Daily Temperatures
```

Keywords:

```text
Nearest

First Greater

First Smaller

Next

Previous
```

---

# Core Idea

Before inserting current element:

```text
Remove Elements

That Can Never Be Useful Again
```

---

# Types

## Monotonic Increasing Stack

Stack:

```text
1 3 5 8
```

Top:

```text
8
```

Used for:

```text
Previous Smaller

Next Smaller
```

---

## Monotonic Decreasing Stack

Stack:

```text
9 7 5 2
```

Top:

```text
2
```

Used for:

```text
Previous Greater

Next Greater
```

---

# Generic Template

```cpp
stack<int> st;

for (int i = 0; i < n; i++) {

    while (!st.empty()
           && bad(st.top(),
                  arr[i])) {

        st.pop();
    }

    process();

    st.push(arr[i]);
}
```

---

# Next Greater Element

## Problem

For every element:

```text
Find First Greater
On Right Side
```

---

Example

```text
2 1 5 3 4

Answer

5 5 -1 4 -1
```

---

Template

```cpp
vector<int> ans(n, -1);

stack<int> st;

for (int i = n - 1;
     i >= 0;
     i--) {

    while (!st.empty()
           && st.top() <= arr[i]) {

        st.pop();
    }

    if (!st.empty())
        ans[i] = st.top();

    st.push(arr[i]);
}
```

---

# Next Smaller Element

Example

```text
5 2 4 1

Answer

2 1 1 -1
```

---

Template

```cpp
while (!st.empty()
       && st.top() >= arr[i]) {

    st.pop();
}
```

Everything else same.

---

# Previous Greater Element

Traverse:

```text
Left → Right
```

---

Template

```cpp
for (int i = 0;
     i < n;
     i++) {

    while (!st.empty()
           && st.top() <= arr[i]) {

        st.pop();
    }

    if (!st.empty())
        ans[i] = st.top();

    st.push(arr[i]);
}
```

---

# Previous Smaller Element

Template

```cpp
while (!st.empty()
       && st.top() >= arr[i]) {

    st.pop();
}
```

---

# Index Version

Very common.

Store:

```cpp
stack<int> st;
```

where stack contains:

```text
Indices
```

instead of values.

---

Why?

Need:

```text
Distance

Length

Window Size
```

---

Example

```cpp
st.push(i);
```

instead of

```cpp
st.push(arr[i]);
```

---

# Stock Span Problem

Recognition:

```text
How Many Consecutive Days
Before Current Day?
```

---

Example

```text
Price

100 80 60 70 60 75 85

Span

1 1 1 2 1 4 6
```

---

Template Idea

```text
Previous Greater Element
```

using indices.

---

Complexity

```text
O(n)
```

---

# Daily Temperatures

Recognition:

```text
When Is Next Warmer Day?
```

---

Need:

```text
Next Greater Element
```

using indices.

---

Answer:

```text
next_index - current_index
```

---

# Largest Rectangle In Histogram

Most important monotonic stack problem.

Recognition:

```text
Histogram

Largest Area

Rectangle
```

---

Idea

Need:

```text
Previous Smaller

Next Smaller
```

for each bar.

---

Complexity

```text
O(n)
```

instead of

```text
O(n²)
```

---

# Sum Of Subarray Minimums

Recognition:

```text
Subarray Minimums

Contribution Technique
```

---

Need:

```text
Previous Smaller

Next Smaller
```

---

Very common advanced use.

---

# Monotonic Stack Complexity

Every element:

```text
Pushed Once

Popped Once
```

Therefore:

```text
O(n)
```

---

Proof

Not:

```text
n pops per element
```

because each element dies once.

---

# Common Problems

### Easy

```text
Next Greater Element I

Next Greater Element II

Stock Span
```

---

### Medium

```text
Daily Temperatures

Online Stock Span

Asteroid Collision
```

---

### Hard

```text
Largest Rectangle In Histogram

Maximal Rectangle

Sum Of Subarray Minimums
```

---

# Common Mistakes

## Wrong Traversal Direction

Next Greater:

```text
Right → Left
```

usually easier.

---

Previous Greater:

```text
Left → Right
```

---

## Using Values Instead Of Indices

Need indices when calculating:

```text
Distance

Span

Width
```

---

## Wrong Comparison

Next Greater:

```cpp
<=
```

---

Next Smaller:

```cpp
>=
```

---

One symbol wrong:

```text
Wrong Answer
```

---

## Forgetting Default Answer

Example:

```cpp
vector<int> ans(n, -1);
```

Needed for elements with:

```text
No Greater Element
```

---

# Recognition Cheat Sheet

If problem says:

```text
Next Greater
```

Think:

```text
Monotonic Decreasing Stack
```

---

If problem says:

```text
Next Smaller
```

Think:

```text
Monotonic Increasing Stack
```

---

If problem says:

```text
Nearest Greater
```

Think:

```text
Monotonic Stack
```

---

If problem says:

```text
Histogram
```

Think:

```text
Previous Smaller

Next Smaller
```

---

# Quick Memory Trick

```text
Greater
    ↓
Pop Smaller

Smaller
    ↓
Pop Greater
```

---

# Connection To Other Patterns

```text
Stack
    ↓
Monotonic Stack

Monotonic Stack
    ↓
Next Greater

Monotonic Stack
    ↓
Stock Span

Monotonic Stack
    ↓
Histogram

Monotonic Stack
    ↓
Subarray Minimums
```

---

# One-Line Summary

```text
A Monotonic Stack maintains sorted stack order to efficiently find nearest greater/smaller elements in O(n) time.
```
