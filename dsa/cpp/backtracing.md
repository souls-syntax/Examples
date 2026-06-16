# Backtracking Pattern Handbook

## What is Backtracking?

Backtracking is a technique for exploring all possible solutions by:

```text
Choose
    ↓
Explore
    ↓
Undo (Backtrack)
```

Think:

```text
Decision Tree Traversal
```

---

## Recognition

Use Backtracking when you see:

```text
Generate All

Find All Solutions

All Permutations

All Combinations

All Subsets

N Queens

Sudoku

Word Search

Maze Problems
```

Keywords:

```text
Every

All

Possible

Ways

Configurations
```

---

## Core Idea

At each step:

```text
Choose Option

Go Deeper

Undo Choice
```

This "Undo Choice" step is what separates:

```text
Recursion

from

Backtracking
```

---

# Generic Template

```cpp
void backtrack(State state) {

    if (solution_found) {

        store_answer();

        return;
    }

    for (auto choice : choices) {

        make_choice(choice);

        backtrack(next_state);

        undo_choice(choice);
    }
}
```

---

# The Golden Template

Memorize this.

```cpp
for (choice) {

    choose();

    recurse();

    unchoose();
}
```

---

# Decision Tree View

Example:

```text
Choose A/B

            Start
           /     \
          A       B
         / \     / \
       AA  AB  BA  BB
```

Backtracking explores:

```text
Entire Tree
```

---

# Pattern 1: Generate Subsets

## Problem

```text
Take Element

OR

Don't Take Element
```

---

Decision Tree

```text
1 2

         []
        /  \
       1    X
      / \  / \
    2  X 2  X
```

---

Template

```cpp
void solve(int index) {

    if (index == n) {

        save_subset();

        return;
    }

    // Take
    subset.push_back(arr[index]);

    solve(index + 1);

    subset.pop_back();

    // Not Take
    solve(index + 1);
}
```

---

Complexity

```text
O(2^n)
```

---

# Pattern 2: Generate Permutations

## Idea

Pick one unused element.

---

Example

```text
1 2 3

Choose:

1
2
3
```

at each level.

---

Template

```cpp
void solve() {

    if (current.size() == n) {

        save_answer();

        return;
    }

    for (int i = 0; i < n; i++) {

        if (used[i])
            continue;

        used[i] = true;

        current.push_back(arr[i]);

        solve();

        current.pop_back();

        used[i] = false;
    }
}
```

---

Complexity

```text
O(n!)
```

---

# Pattern 3: Combinations

Choose:

```text
k out of n
```

---

Template

```cpp
void solve(int start) {

    if (current.size() == k) {

        save_answer();

        return;
    }

    for (int i = start;
         i < n;
         i++) {

        current.push_back(arr[i]);

        solve(i + 1);

        current.pop_back();
    }
}
```

---

# Pattern 4: N Queens

## Recognition

```text
Place Objects

Must Satisfy Constraints
```

---

Idea

```text
Place Queen

Check Safety

Continue

Backtrack
```

---

Template

```cpp
void place(int row) {

    if (row == n) {

        save_board();

        return;
    }

    for (int col = 0;
         col < n;
         col++) {

        if (!safe(row, col))
            continue;

        place_queen(row, col);

        place(row + 1);

        remove_queen(row, col);
    }
}
```

---

# Pattern 5: Grid Backtracking

Examples:

```text
Word Search

Maze

Rat In Maze

Path Problems
```

---

Template

```cpp
void dfs(int r, int c) {

    if (goal)
        return;

    mark_visited();

    for (direction) {

        if (valid)
            dfs(next);
    }

    unmark_visited();
}
```

---

# State Design

Most important skill.

State usually contains:

```text
Current Position

Current Answer

Used Elements

Visited Cells

Remaining Choices
```

---

# Complexity Formula

General:

```text
Branching Factor ^ Depth
```

---

Example

Subsets:

```text
2 choices

depth = n

O(2^n)
```

---

Example

Permutations:

```text
n!

O(n!)
```

---

# Common Problems

### Easy

```text
Subsets

Subsets II

Combinations
```

---

### Medium

```text
Permutations

Combination Sum

Letter Combinations

Generate Parentheses
```

---

### Hard

```text
N Queens

Sudoku Solver

Word Search II
```

---

# Common Mistakes

## Forgetting Undo

Bad:

```cpp
choose();

recurse();
```

Missing:

```cpp
unchoose();
```

---

## Modifying Shared State

Always restore:

```cpp
vector

string

board

visited
```

after recursion.

---

## Wrong Base Case

Most common bug.

Ask:

```text
When do I have a complete solution?
```

---

## Duplicate Answers

Common in:

```text
Permutations II

Subsets II

Combination Sum II
```

Need:

```text
Sorting

Duplicate Skipping
```

---

# Recursion vs Backtracking

Recursion:

```text
Solve Smaller Problem
```

---

Backtracking:

```text
Try Choice

Undo Choice

Try Another Choice
```

---

# Backtracking vs DFS

Backtracking:

```text
Need All Solutions
```

DFS:

```text
Need Traversal
```

Backtracking is often:

```text
DFS + Undo
```

---

# Interview Recognition Cheat Sheet

If problem says:

```text
All Subsets
```

Think:

```text
Take / Not Take
```

---

If problem says:

```text
All Permutations
```

Think:

```text
Used Array
```

---

If problem says:

```text
Place Objects
```

Think:

```text
Backtracking
```

---

If problem says:

```text
Every Valid Configuration
```

Think:

```text
Backtracking
```

---

# Quick Memory Trick

```text
Choose
    ↓
Explore
    ↓
Undo
```

or

```text
Make Choice

Recurse

Backtrack
```

---

# Connection To Other Patterns

```text
Recursion
    ↓
Backtracking

Backtracking
    ↓
N Queens

Backtracking
    ↓
Sudoku

Backtracking
    ↓
Permutations

Backtracking
    ↓
Subsets
```

---

# One-Line Summary

```text
Backtracking explores all possible choices by recursively trying options and undoing them when necessary.
```
