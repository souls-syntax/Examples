
# Java File Handling Cheat Sheet

## What is File Handling?

File Handling allows Java programs to:

```text
Read Files
Write Files
Create Files
Delete Files
Manage Directories
```

Main packages:

```java
java.io
java.nio.file
```

Modern Java prefers:

```java
java.nio.file
```

---

# File Class

Represents a file or directory.

```java
import java.io.File;
```

Create object:

```java
File file =
    new File("data.txt");
```

⚠️ Creating a `File` object does NOT create the actual file.

---

# Create File

```java
file.createNewFile();
```

Returns:

```java
true
false
```

Throws:

```java
IOException
```

---

# Check Existence

```java
file.exists();
```

---

# File Name

```java
file.getName();
```

---

# Absolute Path

```java
file.getAbsolutePath();
```

---

# File Size

```java
file.length();
```

Returns:

```text
Bytes
```

---

# Delete File

```java
file.delete();
```

---

# Directory

Create directory:

```java
File dir =
    new File("myFolder");

dir.mkdir();
```

Multiple directories:

```java
dir.mkdirs();
```

---

# Reading Files

## Scanner

```java
Scanner sc =
    new Scanner(file);
```

Read line:

```java
sc.nextLine();
```

Loop:

```java
while (sc.hasNextLine()) {

    System.out.println(
        sc.nextLine()
    );
}
```

Close:

```java
sc.close();
```

---

# BufferedReader

Faster than Scanner.

```java
BufferedReader br =
    new BufferedReader(
        new FileReader("data.txt")
    );
```

Read line:

```java
String line =
    br.readLine();
```

Loop:

```java
while ((line =
        br.readLine())
        != null) {

}
```

Close:

```java
br.close();
```

---

# Scanner vs BufferedReader

| Scanner            | BufferedReader |
| ------------------ | -------------- |
| Easier             | Faster         |
| Parses data        | Reads text     |
| Slower             | Faster         |
| Interview/Beginner | Production     |

---

# Writing Files

## FileWriter

```java
FileWriter fw =
    new FileWriter("data.txt");
```

Write:

```java
fw.write("Hello");
```

Close:

```java
fw.close();
```

---

# Append Mode

```java
FileWriter fw =
    new FileWriter(
        "data.txt",
        true
    );
```

Without:

```text
Overwrite
```

With:

```text
Append
```

---

# BufferedWriter

More efficient.

```java
BufferedWriter bw =
    new BufferedWriter(
        new FileWriter(
            "data.txt"
        )
    );
```

Write:

```java
bw.write("Hello");
```

New line:

```java
bw.newLine();
```

Close:

```java
bw.close();
```

---

# PrintWriter

Convenient text output.

```java
PrintWriter pw =
    new PrintWriter(
        "data.txt"
    );
```

Write:

```java
pw.println("Hello");

pw.println(123);
```

Close:

```java
pw.close();
```

---

# Try-With-Resources

Preferred way.

Automatically closes resources.

```java
try (
    BufferedReader br =
        new BufferedReader(
            new FileReader(
                "data.txt"
            )
        )
) {

}
```

No need:

```java
finally
```

for cleanup.

---

# NIO Package

Modern file handling.

Package:

```java
java.nio.file
```

Classes:

```java
Path
Paths
Files
```

---

# Path

Represents file path.

```java
Path path =
    Paths.get("data.txt");
```

---

# Check File Exists

```java
Files.exists(path);
```

---

# Create File

```java
Files.createFile(path);
```

---

# Delete File

```java
Files.delete(path);
```

---

# Read Entire File

```java
String content =
    Files.readString(path);
```

Java 11+

---

# Read All Lines

```java
List<String> lines =
    Files.readAllLines(path);
```

---

# Write Entire File

```java
Files.writeString(
    path,
    "Hello Java"
);
```

---

# Copy File

```java
Files.copy(
    source,
    destination
);
```

---

# Move File

```java
Files.move(
    source,
    destination
);
```

---

# File vs Path

| File           | Path          |
| -------------- | ------------- |
| Older API      | Modern API    |
| java.io        | java.nio.file |
| Limited        | More Features |
| Less Preferred | Preferred     |

---

# Serialization

Convert object into byte stream.

Used for:

```text
Saving Objects
Network Transfer
Caching
```

---

# Serializable Interface

```java
class Student
implements Serializable {

}
```

Marker interface.

No methods.

---

# Serialize Object

```java
ObjectOutputStream out =
    new ObjectOutputStream(
        new FileOutputStream(
            "obj.dat"
        )
    );
```

Write:

```java
out.writeObject(obj);
```

---

# Deserialize Object

```java
ObjectInputStream in =
    new ObjectInputStream(
        new FileInputStream(
            "obj.dat"
        )
    );
```

Read:

```java
Student s =
    (Student) in.readObject();
```

---

# transient Keyword

Skip field during serialization.

```java
transient String password;
```

Useful for:

```text
Passwords
Sensitive Data
Temporary Data
```

---

# Common Exceptions

## File Not Found

```java
FileNotFoundException
```

---

## Read/Write Error

```java
IOException
```

---

## Serialization Error

```java
ClassNotFoundException
```

During deserialization.

---

# Common Interview Questions

## Q1

Difference?

```java
FileReader
```

vs

```java
BufferedReader
```

Answer:

```text
BufferedReader faster
```

---

## Q2

Why use Try-With-Resources?

```text
Automatic Resource Cleanup
```

---

## Q3

What is Serialization?

```text
Object → Byte Stream
```

---

## Q4

What is Deserialization?

```text
Byte Stream → Object
```

---

## Q5

Purpose of transient?

```text
Exclude field from serialization
```

---

## Q6

Modern file API?

```java
java.nio.file
```

---

# Most Important Classes

```java
File

Scanner

BufferedReader

FileReader

BufferedWriter

FileWriter

PrintWriter

Path

Paths

Files
```

---

# Most Important Methods

```java
exists()

createNewFile()

delete()

readLine()

write()

readString()

writeString()

copy()

move()
```

---

# Interview Favorites

### Create File

```java
createNewFile()
```

---

### Check Existence

```java
exists()
```

---

### Fast Reading

```java
BufferedReader
```

---

### Fast Writing

```java
BufferedWriter
```

---

### Modern API

```java
Files
Path
```

---

### Auto Close Resources

```java
try-with-resources
```

---

### Object Storage

```java
Serialization
```

---

### Skip Serialization

```java
transient
```

---

# Quick Memory Trick

```text
File
    ↓
Represents File

BufferedReader
    ↓
Fast Read

BufferedWriter
    ↓
Fast Write

Files
    ↓
Modern API

Serializable
    ↓
Save Object

transient
    ↓
Don't Save Field
```

---

# One-Line Summary

```text
Java File Handling enables reading, writing, creating, deleting, and managing files using java.io and the modern java.nio.file APIs.
```
