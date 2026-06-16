# Java Exception Handling Cheat Sheet

## What is an Exception?

An exception is an event that disrupts the normal flow of a program during execution.

Example:

```java
int x = 10 / 0;
```

Output:

```text
ArithmeticException
```

Without exception handling:

```text
Program Crashes
```

---

# Exception Hierarchy

```text
Object
  │
  ▼
Throwable
 ├── Error
 └── Exception
      ├── RuntimeException
      └── Checked Exceptions
```

---

# Throwable

Root class of Java exception system.

Two major subclasses:

```text
Error
Exception
```

---

# Error

Serious JVM problems.

Examples:

```java
OutOfMemoryError

StackOverflowError
```

Generally:

```text
Do NOT handle
```

Fix the underlying issue.

---

# Exception

Problems applications can handle.

Examples:

```java
IOException

SQLException

ArithmeticException
```

---

# Checked vs Unchecked Exceptions

## Checked Exceptions

Compiler checks them.

Must:

```text
Handle
OR
Declare
```

Examples:

```java
IOException

SQLException

FileNotFoundException

ClassNotFoundException
```

---

## Unchecked Exceptions

Occur at runtime.

Compiler does not force handling.

Examples:

```java
ArithmeticException

NullPointerException

ArrayIndexOutOfBoundsException

NumberFormatException
```

---

# Checked vs Unchecked

| Feature         | Checked      | Unchecked        |
| --------------- | ------------ | ---------------- |
| Compiler Checks | Yes          | No               |
| Must Handle     | Yes          | No               |
| Parent Class    | Exception    | RuntimeException |
| When Found      | Compile Time | Runtime Time     |

---

# try

Code that may throw exception.

```java
try {

    int x = 10 / 0;

}
```

---

# catch

Handles exception.

```java
try {

    int x = 10 / 0;

}
catch (ArithmeticException e) {

    System.out.println("Cannot divide by zero");

}
```

Output:

```text
Cannot divide by zero
```

---

# Multiple catch Blocks

```java
try {

}
catch (ArithmeticException e) {

}
catch (NullPointerException e) {

}
```

---

# Multi-Catch

Java 7+

```java
try {

}
catch (ArithmeticException |
       NullPointerException e) {

}
```

---

# finally

Always executes.

```java
try {

}
catch (Exception e) {

}
finally {

    System.out.println("Always Runs");

}
```

Output:

```text
Always Runs
```

Even if exception occurs.

---

# Common finally Use

Resource cleanup.

```java
File
Database
Socket
Scanner
```

---

# Flow Example

```java
try {

    System.out.println("A");

    int x = 10 / 0;

}
catch (Exception e) {

    System.out.println("B");

}
finally {

    System.out.println("C");

}
```

Output:

```text
A
B
C
```

---

# throw

Used to explicitly create an exception.

```java
throw new ArithmeticException();
```

Example:

```java
if (age < 18) {

    throw new IllegalArgumentException(
        "Too young"
    );

}
```

---

# throws

Used in method declaration.

```java
public void readFile()
        throws IOException {

}
```

Meaning:

```text
I won't handle it here.
Caller must handle it.
```

---

# throw vs throws

| throw                | throws                   |
| -------------------- | ------------------------ |
| Creates exception    | Declares exception       |
| Inside method        | Method signature         |
| One exception object | Multiple exception types |

---

# Example

## throw

```java
throw new Exception();
```

---

## throws

```java
public void test()
        throws Exception
```

---

# Custom Exception

Create your own exception.

```java
class InvalidAgeException
        extends Exception {

}
```

Usage:

```java
throw new InvalidAgeException();
```

---

# Common Runtime Exceptions

## NullPointerException

```java
String s = null;

s.length();
```

---

## ArithmeticException

```java
10 / 0;
```

---

## ArrayIndexOutOfBoundsException

```java
int[] arr = {1,2};

arr[5];
```

---

## NumberFormatException

```java
Integer.parseInt("abc");
```

---

## ClassCastException

```java
Object x = "Hello";

Integer y = (Integer)x;
```

---

# Exception Propagation

If not handled:

```java
method3()
```

throws to

```java
method2()
```

throws to

```java
method1()
```

throws to JVM.

---

# Try-With-Resources

Automatically closes resources.

```java
try (
    Scanner sc =
        new Scanner(file)
) {

}
```

No need:

```java
finally
```

for closing.

---

# Advantages

```text
Cleaner Code

Automatic Resource Cleanup

Safer
```

---

# Common Interview Questions

## Q1

Difference?

```java
throw
```

vs

```java
throws
```

Answer:

```text
throw  → Create Exception

throws → Declare Exception
```

---

## Q2

Can finally be skipped?

Usually:

```text
No
```

Exception:

```java
System.exit(0);
```

---

## Q3

Can try exist without catch?

Yes.

```java
try {

}
finally {

}
```

Valid.

---

## Q4

Can catch exist without try?

```text
No
```

---

## Q5

Can finally exist without try?

```text
No
```

---

# Exception Handling Order

Wrong:

```java
catch(Exception e)

catch(IOException e)
```

Reason:

```text
Unreachable Code
```

---

Correct:

```java
catch(IOException e)

catch(Exception e)
```

Always:

```text
Specific → General
```

---

# Interview Trap

```java
try {

    return 1;

}
finally {

    System.out.println("Hi");

}
```

Output:

```text
Hi
```

finally executes before method returns.

---

# Exception Keywords

| Keyword | Purpose           |
| ------- | ----------------- |
| try     | Risky code        |
| catch   | Handle exception  |
| finally | Always execute    |
| throw   | Create exception  |
| throws  | Declare exception |

---

# Best Practices

## Catch Specific Exceptions

Bad:

```java
catch(Exception e)
```

Better:

```java
catch(IOException e)
```

---

## Don't Ignore Exceptions

Bad:

```java
catch(Exception e) {

}
```

---

## Log Useful Information

```java
e.printStackTrace();
```

or

```java
System.out.println(
    e.getMessage()
);
```

---

# Interview Favorites

### Checked Exception

```java
IOException
SQLException
```

---

### Unchecked Exception

```java
NullPointerException

ArithmeticException

ArrayIndexOutOfBoundsException
```

---

### Explicit Exception

```java
throw
```

---

### Method Declaration

```java
throws
```

---

### Always Executes

```java
finally
```

---

### Root Class

```java
Throwable
```

---

# Quick Memory Trick

```text
Checked
    ↓
Compiler cares

Unchecked
    ↓
Programmer cares
```

---

# One-Line Summary

```text
try      → Risky code

catch    → Handle problem

finally  → Cleanup

throw    → Create exception

throws   → Pass responsibility
```

---

# 90% Interview Answers

```text
Checked Exceptions
Unchecked Exceptions

try-catch-finally

throw vs throws

Exception Propagation

Custom Exceptions

Try-With-Resources
```

Master these topics and you'll answer most Java exception questions comfortably.
