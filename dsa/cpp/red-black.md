# Red-Black Tree Handbook

## What is a Red-Black Tree?

A Red-Black Tree is a:

```text
Self-Balancing BST
```

that guarantees:

```text
O(log n)
```

operations.

---

# Why Do We Need It?

Normal BST:

```text
Can Become

Linked List
```

Example:

```text
1
 \
  2
   \
    3
     \
      4
```

---

Search:

```text
O(n)
```

Bad.

---

Red-Black Tree prevents this.

---

# Used In

C++:

```cpp
set

map

multiset

multimap
```

internally use:

```text
Red-Black Tree
```

---

Java:

```text
TreeSet

TreeMap
```

also use Red-Black Trees.

---

# Node Colors

Every node is:

```text
RED

or

BLACK
```

---

Example

```text
        10(B)

       /     \

    5(R)    20(R)
```

---

# Red-Black Properties

Must ALWAYS hold.

---

## Property 1

Every node is:

```text
Red

or

Black
```

---

## Property 2

Root is:

```text
Black
```

---

## Property 3

All NULL leaves are:

```text
Black
```

---

## Property 4

No two red nodes adjacent.

Bad:

```text
Red
 ↓
Red
```

Forbidden.

---

## Property 5

Every root-to-leaf path contains same number of black nodes.

Called:

```text
Black Height
```

---

# Why These Rules Matter

They prevent:

```text
Tall Skinny Trees
```

---

Guarantee:

```text
Height

≤ 2 log(n+1)
```

---

Therefore:

```text
Search

Insert

Delete
```

all remain:

```text
O(log n)
```

---

# Rotations

Main balancing tool.

---

## Left Rotation

Before:

```text
      x
       \
        y
```

---

After:

```text
        y
       /
      x
```

---

Purpose:

```text
Move Node Up
```

---

## Right Rotation

Before:

```text
        y
       /
      x
```

---

After:

```text
      x
       \
        y
```

---

Purpose:

```text
Move Node Up
```

---

# Insertion

Step 1:

```text
Normal BST Insert
```

---

New node:

```text
Red
```

---

Step 2:

```text
Fix Violations
```

using:

```text
Recolor

Rotate
```

---

# Recoloring

Example:

```text
Parent = Red

Uncle = Red
```

---

Solution:

```text
Parent → Black

Uncle → Black

Grandparent → Red
```

---

# Rotation Cases

Example:

```text
Red Parent

Red Child
```

Need:

```text
Rotation
```

to restore balance.

---

# Deletion

More complicated than insertion.

Interview usually asks:

```text
Concept
```

not implementation.

---

Deletion may create:

```text
Double Black
```

problem.

---

Fix with:

```text
Rotations

Recoloring
```

---

# Complexity

| Operation | Complexity |
|------------|------------|
| Search | O(log n) |
| Insert | O(log n) |
| Delete | O(log n) |
| Min | O(log n) |
| Max | O(log n) |

---

# Red-Black vs AVL

## AVL

```text
More Strictly Balanced
```

---

Search:

```text
Slightly Faster
```

---

Insert/Delete:

```text
More Rotations
```

---

## Red-Black

```text
Less Strict
```

---

Fewer Rotations.

Better for:

```text
Frequent Updates
```

---

# AVL vs Red-Black

| AVL | Red-Black |
|------|------|
| Stricter | Looser |
| Faster Search | Faster Updates |
| More Rotations | Fewer Rotations |

---

# Recognition Cheat Sheet

If interviewer asks:

```text
How Does std::set Work?
```

Answer:

```text
Red-Black Tree
```

---

If asked:

```text
How Does TreeMap Work?
```

Answer:

```text
Red-Black Tree
```

---

If asked:

```text
How Are O(log n) Operations Guaranteed?
```

Answer:

```text
Self-Balancing BST
```

---

# Common Interview Questions

## Why Not Use BST?

```text
Can Degenerate

To O(n)
```

---

## Why Colors?

```text
Maintain Balance
```

---

## What Maintains Balance?

```text
Rotations

Recoloring
```

---

## What Uses Red-Black Trees?

```cpp
set
map
multiset
multimap
```

---

# Quick Memory Trick

```text
BST
    ↓
Can Become O(n)

Red-Black
    ↓
Rotations

+
Colors

↓

O(log n)
```

---

# One-Line Summary

```text
A Red-Black Tree is a self-balancing BST that uses colors and rotations to guarantee O(log n) search, insertion, and deletion.
```
