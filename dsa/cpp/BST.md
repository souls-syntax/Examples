# Binary Search Tree (BST) Pattern Handbook

## What is a BST?

A Binary Search Tree is a Binary Tree with an ordering property.

For every node:

```text
Left Subtree
    <
Current Node
    <
Right Subtree
```

---

# Example

```text
        8
      /   \
     3     10
    / \      \
   1   6      14
      / \     /
     4   7   13
```

Valid BST.

---

# BST Property

For every node:

```text
All Values In Left Subtree
    <
Node Value

All Values In Right Subtree
    >
Node Value
```

---

Important:

```text
Not Just Immediate Children

Entire Subtree
```

must satisfy rule.

---

# Why BST?

Provides:

```text
Fast Search

Fast Insert

Fast Delete
```

---

Balanced BST:

```text
O(log n)
```

operations.

---

Worst Case:

```text
O(n)
```

operations.

---

# BST vs Binary Tree

## Binary Tree

```text
Only Structure Matters
```

---

Example:

```text
      5
     / \
    9   1
```

Valid binary tree.

Not BST.

---

## BST

```text
Structure

+

Ordering Property
```

required.

---

# Search In BST

Recognition:

```text
Find Value
```

---

Idea

Use ordering.

---

Template

```cpp
TreeNode* searchBST(
    TreeNode* root,
    int target
) {

    while (root) {

        if (root->val == target)
            return root;

        if (target < root->val)
            root = root->left;
        else
            root = root->right;
    }

    return nullptr;
}
```

---

Complexity

Balanced:

```text
O(log n)
```

---

Worst:

```text
O(n)
```

---

# Insert Into BST

Recognition:

```text
Add New Value
```

---

Template

```cpp
TreeNode* insert(
    TreeNode* root,
    int val
) {

    if (!root)
        return new TreeNode(val);

    if (val < root->val)
        root->left =
            insert(
                root->left,
                val
            );

    else
        root->right =
            insert(
                root->right,
                val
            );

    return root;
}
```

---

Complexity

```text
O(log n)
```

balanced.

---

# Minimum Value

Always:

```text
Leftmost Node
```

---

Template

```cpp
TreeNode* curr = root;

while (curr->left)
    curr = curr->left;
```

---

# Maximum Value

Always:

```text
Rightmost Node
```

---

Template

```cpp
TreeNode* curr = root;

while (curr->right)
    curr = curr->right;
```

---

# Inorder Traversal Property

Most important BST property.

---

For any BST:

```text
Inorder Traversal

=

Sorted Order
```

---

Example

```text
1 3 4 6 7 8 10 13 14
```

Always sorted.

---

Interview favorite.

---

# Validate BST

Recognition:

```text
Is This A Valid BST?
```

---

Wrong Approach

```text
Check Children Only
```

Not enough.

---

Correct Idea

Each node has:

```text
Valid Range
```

---

Template

```cpp
bool validate(
    TreeNode* root,
    long long low,
    long long high
) {

    if (!root)
        return true;

    if (root->val <= low
        ||
        root->val >= high)
        return false;

    return validate(
                root->left,
                low,
                root->val
           )
           &&
           validate(
                root->right,
                root->val,
                high
           );
}
```

---

Complexity

```text
O(n)
```

---

# Delete Node In BST

Most asked BST problem.

---

Three cases.

---

## Case 1

Leaf Node.

```text
Delete Directly
```

---

Example

```text
    5
   /
  2
```

Delete:

```text
2
```

---

## Case 2

One Child.

```text
Replace With Child
```

---

Example

```text
    5
   /
  2
 /
1
```

Delete:

```text
2
```

Result:

```text
    5
   /
  1
```

---

## Case 3

Two Children.

Use:

```text
Inorder Successor
```

or

```text
Inorder Predecessor
```

---

Most common:

```text
Smallest Node

In Right Subtree
```

---

# Inorder Successor

Definition:

```text
Next Greater Element
```

in BST.

---

Example

```text
4
```

Successor:

```text
5
```

---

Idea

```text
Go Right

Then Left As Much As Possible
```

---

# Inorder Predecessor

Definition:

```text
Previous Smaller Element
```

---

Idea

```text
Go Left

Then Right As Much As Possible
```

---

# Kth Smallest Element

Recognition:

```text
Kth Smallest

Kth Largest
```

---

Key Property:

```text
Inorder

=

Sorted Order
```

---

Template Idea

```text
Inorder Traversal

Count Nodes
```

---

Complexity

```text
O(n)
```

---

# Lowest Common Ancestor In BST

Recognition:

```text
LCA

BST
```

---

Key Property:

```text
BST Ordering
```

---

Template

```cpp
while (root) {

    if (
        p->val < root->val
        &&
        q->val < root->val
    )
        root = root->left;

    else if (
        p->val > root->val
        &&
        q->val > root->val
    )
        root = root->right;

    else
        return root;
}
```

---

Complexity

```text
O(log n)
```

balanced.

---

# Balanced vs Unbalanced BST

Balanced:

```text
Height

≈ log n
```

---

Example

```text
      4
     / \
    2   6
```

---

Unbalanced:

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

Height:

```text
O(n)
```

---

Operations degrade to:

```text
O(n)
```

---

# Self-Balancing BSTs

Examples:

```text
AVL Tree

Red Black Tree

Treap

Splay Tree
```

---

Goal:

```text
Maintain O(log n)
```

height.

---

# Complexity Table

| Operation | Average | Worst |
|------------|------------|------------|
| Search | O(log n) | O(n) |
| Insert | O(log n) | O(n) |
| Delete | O(log n) | O(n) |
| Min | O(log n) | O(n) |
| Max | O(log n) | O(n) |

---

# Common Problems

### Easy

```text
Search BST

Minimum Value

Maximum Value
```

---

### Medium

```text
Validate BST

Insert BST

Delete BST

Kth Smallest
```

---

### Hard

```text
Recover BST

BST Iterator

Construct BST
```

---

# Common Mistakes

## Checking Only Children

Wrong.

Need:

```text
Entire Valid Range
```

---

## Forgetting BST Property

Many problems become:

```text
O(log n)
```

using BST ordering.

---

## Wrong Delete Logic

Must handle:

```text
0 Child

1 Child

2 Children
```

separately.

---

## Using BST Logic On Binary Tree

Only valid if:

```text
BST Property Exists
```

---

# Recognition Cheat Sheet

If problem says:

```text
Sorted Tree
```

Think:

```text
BST
```

---

If problem says:

```text
Kth Smallest
```

Think:

```text
Inorder Traversal
```

---

If problem says:

```text
Next Greater
```

Think:

```text
Successor
```

---

If problem says:

```text
Validate Tree
```

Think:

```text
Range Check
```

---

# Quick Memory Trick

```text
BST

↓

Left Smaller

↓

Node

↓

Right Larger
```

---

# Connection To Other Patterns

```text
Trees
    ↓
BST

BST
    ↓
Inorder Sorted

BST
    ↓
LCA

BST
    ↓
Successor / Predecessor
```

---

# One-Line Summary

```text
A BST is a binary tree that maintains sorted ordering, enabling efficient search, insertion, and deletion operations.
```
