# Java StringBuilder Cheat Sheet

## Creating a StringBuilder

```java
StringBuilder sb = new StringBuilder();

StringBuilder sb2 = new StringBuilder("Hello");

StringBuilder sb3 = new StringBuilder(100); // Initial capacity
```

---

## Why Use StringBuilder?

Strings are immutable:

```java
String s = "";

s += "a";
s += "b";
s += "c";
```

Creates multiple String objects.

Use StringBuilder for efficient modifications:

```java
StringBuilder sb = new StringBuilder();

sb.append("a");
sb.append("b");
sb.append("c");
```

---

## Append

```java
sb.append("Hello");

sb.append('A');

sb.append(123);

sb.append(true);
```

Result:

```java
"HelloA123true"
```

---

## Insert

```java
StringBuilder sb = new StringBuilder("Hlo");

sb.insert(1, "el");

// Hello
```

---

## Delete

```java
StringBuilder sb = new StringBuilder("Hello");

sb.delete(1, 4);

// Ho
```

Delete one character:

```java
sb.deleteCharAt(1);
```

---

## Replace

```java
StringBuilder sb = new StringBuilder("Hello");

sb.replace(1, 4, "abc");

// Habco
```

---

## Reverse

```java
StringBuilder sb = new StringBuilder("abc");

sb.reverse();

// cba
```

---

## Character Access

```java
sb.charAt(0);

sb.charAt(sb.length() - 1);
```

---

## Update Character

```java
sb.setCharAt(0, 'X');
```

---

## Length

```java
sb.length();
```

---

## Capacity

```java
sb.capacity();
```

Example:

```java
StringBuilder sb = new StringBuilder();

System.out.println(sb.capacity()); // 16
```

---

## Convert to String

```java
String result = sb.toString();
```

---

## String → StringBuilder

```java
String s = "Hello";

StringBuilder sb =
    new StringBuilder(s);
```

---

## StringBuilder → String

```java
String s = sb.toString();
```

---

## Substring

```java
sb.substring(2);

sb.substring(1, 4);
```

⚠️ Returns a String, not a StringBuilder.

---

## Useful Methods

| Method                     | Description          |
| -------------------------- | -------------------- |
| `append(x)`                | Add to end           |
| `insert(i, x)`             | Insert at index      |
| `delete(start, end)`       | Delete range         |
| `deleteCharAt(i)`          | Delete one character |
| `replace(start, end, str)` | Replace range        |
| `reverse()`                | Reverse contents     |
| `charAt(i)`                | Get character        |
| `setCharAt(i, c)`          | Update character     |
| `length()`                 | Current length       |
| `capacity()`               | Current capacity     |
| `substring()`              | Extract substring    |
| `toString()`               | Convert to String    |

---

## Common Interview Patterns

### Reverse String

```java
String reversed =
    new StringBuilder(s)
        .reverse()
        .toString();
```

---

### Build String Efficiently

```java
StringBuilder sb = new StringBuilder();

for (int i = 0; i < n; i++) {
    sb.append(i);
}

String result = sb.toString();
```

---

### Remove Last Character

```java
sb.deleteCharAt(sb.length() - 1);
```

---

### Check Palindrome

```java
String reversed =
    new StringBuilder(s)
        .reverse()
        .toString();

boolean isPalindrome =
    s.equals(reversed);
```

---

### Build From Character Array

```java
char[] arr = {'a', 'b', 'c'};

StringBuilder sb = new StringBuilder();

for (char c : arr) {
    sb.append(c);
}
```

---

## Time Complexity

| Operation     | Complexity     |
| ------------- | -------------- |
| `append()`    | O(1) amortized |
| `charAt()`    | O(1)           |
| `setCharAt()` | O(1)           |
| `insert()`    | O(n)           |
| `delete()`    | O(n)           |
| `replace()`   | O(n)           |
| `reverse()`   | O(n)           |
| `toString()`  | O(n)           |

---

## Important Notes

* `String` is immutable; `StringBuilder` is mutable.
* Prefer `StringBuilder` for repeated string modifications.
* `append()` is much faster than repeated `+` concatenation in loops.
* `reverse()` is commonly used in palindrome and string manipulation problems.
* `substring()` returns a `String`, not a `StringBuilder`.
* Not thread-safe. Use `StringBuffer` if synchronization is required.
