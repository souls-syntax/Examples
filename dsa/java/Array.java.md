# Java Arrays Cheat Sheet

## Creating Arrays

```java
// Fixed-size array (default values: 0 for int)
int[] arr = new int[5];

// Inline initialization
int[] arr = {1, 2, 3, 4, 5};

// 2D array (3 rows, 4 columns)
int[][] matrix = new int[3][4];
```

---

## Arrays Utility Class

```java
import java.util.Arrays;
```

| Method                              | Description                              |
| ----------------------------------- | ---------------------------------------- |
| `Arrays.sort(arr)`                  | Sort array in ascending order (in-place) |
| `Arrays.sort(arr, from, to)`        | Sort a subrange                          |
| `Arrays.binarySearch(arr, key)`     | Binary search (array must be sorted)     |
| `Arrays.fill(arr, value)`           | Fill entire array                        |
| `Arrays.fill(arr, from, to, value)` | Fill a subrange                          |
| `Arrays.copyOf(arr, newLength)`     | Copy array with new length               |
| `Arrays.copyOfRange(arr, from, to)` | Copy a subrange                          |
| `Arrays.equals(arr1, arr2)`         | Compare arrays for equality              |
| `Arrays.deepEquals(arr1, arr2)`     | Compare multidimensional arrays          |
| `Arrays.toString(arr)`              | Convert array to string                  |
| `Arrays.deepToString(arr)`          | Convert multidimensional array to string |
| `Arrays.stream(arr)`                | Create a stream from array               |
| `Arrays.asList(arr)`                | Convert object array to fixed-size list  |

---

## Fast Array Copy

```java
System.arraycopy(
    src,      // source array
    srcPos,   // start position in source
    dest,     // destination array
    destPos,  // start position in destination
    length    // number of elements
);
```

Example:

```java
int[] src = {1, 2, 3, 4};
int[] dest = new int[4];

System.arraycopy(src, 0, dest, 0, src.length);
```

---

## Array Length

```java
arr.length          // field, NOT a method

matrix.length       // number of rows
matrix[0].length    // number of columns in first row
```

---

## Sorting with Comparator (Object Arrays Only)

```java
import java.util.Comparator;

String[] fruits = {"banana", "apple"};

// Reverse alphabetical order
Arrays.sort(fruits, Comparator.reverseOrder());

// Sort by string length
Arrays.sort(fruits, (a, b) -> a.length() - b.length());
```

---

## Streams on Arrays

```java
int[] arr = {1, 2, 3, 4, 5};

int sum    = Arrays.stream(arr).sum();
int max    = Arrays.stream(arr).max().getAsInt();
int min    = Arrays.stream(arr).min().getAsInt();
double avg = Arrays.stream(arr).average().getAsDouble();

int[] filtered =
    Arrays.stream(arr)
          .filter(x -> x > 2)
          .toArray();
```

---

## String Conversions

```java
int[] arr = {1, 2, 3};

System.out.println(Arrays.toString(arr));
// [1, 2, 3]
```

```java
int[][] matrix = {
    {1, 2},
    {3, 4}
};

System.out.println(Arrays.deepToString(matrix));
// [[1, 2], [3, 4]]
```

---

## Default Values

| Type              | Default Value |
| ----------------- | ------------- |
| `byte`            | `0`           |
| `short`           | `0`           |
| `int`             | `0`           |
| `long`            | `0L`          |
| `float`           | `0.0f`        |
| `double`          | `0.0`         |
| `char`            | `'\u0000'`    |
| `boolean`         | `false`       |
| Object References | `null`        |

---

## Quick Interview Reminders

```java
arr.length

Arrays.sort(arr);              // O(n log n)

Arrays.binarySearch(arr, key); // O(log n)

Arrays.fill(arr, 0);

Arrays.copyOf(arr, newLen);

Arrays.equals(a, b);

Arrays.toString(arr);
```

### Important Notes

* Arrays have a fixed size after creation.
* `length` is a field, not a method.
* `Arrays.binarySearch()` requires a sorted array.
* `Arrays.asList()` works correctly for object arrays (`String[]`, `Integer[]`), not primitive arrays (`int[]`).
