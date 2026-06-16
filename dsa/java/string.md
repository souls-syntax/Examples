# Java String Cheat Sheet

## Creating Strings

```java
String s1 = "Hello";

String s2 = new String("Hello");

String empty = "";
```

---

## Length & Character Access

```java
String s = "Hello";

s.length();      // 5

s.charAt(0);     // 'H'
s.charAt(4);     // 'o'
```

---

## Substrings

```java
String s = "Hello World";

s.substring(0, 5);   // "Hello"

s.substring(6);      // "World"
```

---

## Comparison

```java
String a = "Hello";
String b = "hello";

a.equals(b);             // false

a.equalsIgnoreCase(b);   // true

a.compareTo(b);          // lexicographical comparison
```

⚠️ Never use `==` to compare String contents.

```java
a.equals(b); // Correct
```

---

## Searching

```java
String s = "banana";

s.contains("ana");   // true

s.indexOf('a');      // 1

s.lastIndexOf('a');  // 5

s.startsWith("ba");  // true

s.endsWith("na");    // true
```

---

## Case Conversion

```java
String s = "Hello";

s.toLowerCase();   // "hello"

s.toUpperCase();   // "HELLO"
```

---

## Trimming & Replacing

```java
String s = "  hello  ";

s.trim();                 // "hello"

s.replace('l', 'x');      // "hexxo"

s.replace("ll", "yy");    // "heyyo"
```

---

## Splitting

```java
String s = "a,b,c";

String[] parts = s.split(",");

// ["a", "b", "c"]
```

---

## Joining

```java
String result =
    String.join("-", "a", "b", "c");

// "a-b-c"
```

---

## String → Number

```java
int x = Integer.parseInt("123");

long y = Long.parseLong("123");

double z = Double.parseDouble("12.5");
```

---

## Number → String

```java
String s1 = String.valueOf(123);

String s2 = Integer.toString(123);
```

---

## String → Char Array

```java
char[] chars = s.toCharArray();
```

---

## Char Array → String

```java
char[] chars = {'H', 'i'};

String s = new String(chars);
```

---

## StringBuilder

Use when modifying strings repeatedly.

```java
StringBuilder sb = new StringBuilder();

sb.append("Hello");

sb.append(" World");

String result = sb.toString();
```

### Common StringBuilder Methods

```java
sb.append("abc");

sb.insert(1, "X");

sb.delete(1, 3);

sb.reverse();

sb.setCharAt(0, 'A');

sb.length();

sb.toString();
```

---

## Converting Between String & ArrayList

### String → ArrayList<Character>

```java
ArrayList<Character> list = new ArrayList<>();

for (char c : s.toCharArray()) {
    list.add(c);
}
```

### ArrayList<Character> → String

```java
StringBuilder sb = new StringBuilder();

for (char c : list) {
    sb.append(c);
}

String result = sb.toString();
```

---

## Useful Methods

| Method          | Description           |
| --------------- | --------------------- |
| `length()`      | String length         |
| `charAt(i)`     | Character at index    |
| `substring()`   | Extract substring     |
| `equals()`      | Compare contents      |
| `compareTo()`   | Lexicographic compare |
| `contains()`    | Check substring       |
| `indexOf()`     | First occurrence      |
| `lastIndexOf()` | Last occurrence       |
| `startsWith()`  | Prefix check          |
| `endsWith()`    | Suffix check          |
| `replace()`     | Replace text          |
| `split()`       | Split string          |
| `trim()`        | Remove outer spaces   |
| `toLowerCase()` | Lowercase             |
| `toUpperCase()` | Uppercase             |

---

## Common Interview Patterns

### Reverse a String

```java
String reversed =
    new StringBuilder(s)
        .reverse()
        .toString();
```

### Check Palindrome

```java
s.equals(
    new StringBuilder(s)
        .reverse()
        .toString()
);
```

### Count Character Frequency

```java
int[] freq = new int[26];

for (char c : s.toCharArray()) {
    freq[c - 'a']++;
}
```

### Iterate Through Characters

```java
for (int i = 0; i < s.length(); i++) {
    char c = s.charAt(i);
}
```

### Sort Characters

```java
char[] arr = s.toCharArray();

Arrays.sort(arr);

String sorted = new String(arr);
```

---

## Time Complexity

| Operation                | Complexity     |
| ------------------------ | -------------- |
| `length()`               | O(1)           |
| `charAt()`               | O(1)           |
| `substring()`            | O(n)           |
| `contains()`             | O(n)           |
| `indexOf()`              | O(n)           |
| `replace()`              | O(n)           |
| `split()`                | O(n)           |
| `StringBuilder.append()` | O(1) amortized |

---

## Important Notes

* Strings are immutable.
* Every modification creates a new String.
* Use `StringBuilder` for frequent modifications.
* Use `equals()` instead of `==`.
* String indices are 0-based.
