# Binary Search Pattern Handbook

## Recognition

Use Binary Search when you see:

- Sorted array
- Sorted search space
- Monotonic condition
- Minimum valid answer
- Maximum valid answer

---

## Complexity

| Operation | Complexity |
|------------|------------|
| Search | O(log n) |
| Space | O(1) |

---

## Exact Search Template

```cpp
int l = 0;
int r = n - 1;

while (l <= r) {

    int mid = l + (r - l) / 2;

    if (arr[mid] == target)
        return mid;

    if (arr[mid] < target)
        l = mid + 1;
    else
        r = mid - 1;
}

return -1;
```

---

## Lower Bound

First element >= target

```cpp
int l = 0;
int r = n;

while (l < r) {

    int mid = l + (r - l) / 2;

    if (arr[mid] < target)
        l = mid + 1;
    else
        r = mid;
}

return l;
```

---

## Upper Bound

First element > target

```cpp
int l = 0;
int r = n;

while (l < r) {

    int mid = l + (r - l) / 2;

    if (arr[mid] <= target)
        l = mid + 1;
    else
        r = mid;
}

return l;
```

---

## Binary Search on Answer

```cpp
long long l = minimum_answer;
long long r = maximum_answer;

while (l <= r) {

    long long mid =
        l + (r - l) / 2;

    if (check(mid)) {

        ans = mid;
        r = mid - 1;

    } else {

        l = mid + 1;
    }
}
```

---

## STL

```cpp
lower_bound(begin(arr), end(arr), target);

upper_bound(begin(arr), end(arr), target);

binary_search(begin(arr), end(arr), target);
```

---

## Common Problems

- First Bad Version
- Search Insert Position
- Koko Eating Bananas
- Capacity To Ship Packages
- Aggressive Cows

---

## Common Mistakes

- Mid overflow
- Wrong boundaries
- Infinite loop
- No monotonic condition
```
