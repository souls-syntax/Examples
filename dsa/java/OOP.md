# Java OOP Cheat Sheet

## What is OOP?

OOP (Object-Oriented Programming) organizes code around:

```text
Objects
Classes
Data
Behavior
```

Java is heavily OOP-based.

---

# Four Pillars of OOP

```text
1. Encapsulation
2. Inheritance
3. Polymorphism
4. Abstraction
```

---

# Class vs Object

## Class

Blueprint.

```java
class Car {

    String brand;

    void drive() {
        System.out.println("Driving");
    }
}
```

---

## Object

Instance of class.

```java
Car c = new Car();
```

Memory:

```text
Class Definition
      ↓
Object Created in Heap
```

---

# Encapsulation

Bundling data and methods together.

Usually achieved with:

```java
private
public getters/setters
```

Example:

```java
class Student {

    private int age;

    public int getAge() {
        return age;
    }

    public void setAge(int age) {
        this.age = age;
    }
}
```

Benefits:

* Data hiding
* Better security
* Controlled access

---

# Inheritance

Acquire properties from another class.

```java
class Animal {

    void eat() {
        System.out.println("Eating");
    }
}

class Dog extends Animal {

}
```

Usage:

```java
Dog d = new Dog();

d.eat();
```

---

# Types of Inheritance

Java supports:

```text
Single
Multilevel
Hierarchical
```

Example:

```text
Animal
   ↓
Dog
   ↓
Puppy
```

Java does NOT support:

```text
Multiple Inheritance via Classes
```

Because of Diamond Problem.

Instead use:

```java
interface
```

---

# Polymorphism

Same method name, different behavior.

Two types:

---

## Compile-Time Polymorphism

Method Overloading.

```java
class MathUtil {

    int add(int a, int b) {
        return a + b;
    }

    int add(int a, int b, int c) {
        return a + b + c;
    }
}
```

Compiler decides.

---

## Runtime Polymorphism

Method Overriding.

```java
class Animal {

    void sound() {
        System.out.println("Animal");
    }
}

class Dog extends Animal {

    @Override
    void sound() {
        System.out.println("Bark");
    }
}
```

Runtime decides.

---

# Most Important Interview Question

```java
Animal a = new Dog();
```

Called:

```text
Upcasting
```

---

## What Happens?

```java
a.sound();
```

Output:

```text
Bark
```

Child implementation runs.

Runtime polymorphism.

---

## Accessible Methods

```java
Animal a = new Dog();
```

Only methods visible in:

```text
Animal
```

reference type.

But implementation chosen from:

```text
Dog
```

object type.

---

# Abstraction

Hide implementation details.

Show only essential behavior.

---

## Abstract Class

```java
abstract class Animal {

    abstract void sound();
}
```

Cannot create object.

```java
Animal a = new Animal();
```

Compile error.

---

## Concrete Class

```java
class Dog extends Animal {

    void sound() {
        System.out.println("Bark");
    }
}
```

---

# Interface

Pure contract.

```java
interface Flyable {

    void fly();
}
```

Implementation:

```java
class Bird implements Flyable {

    public void fly() {

    }
}
```

---

# Abstract Class vs Interface

| Feature              | Abstract Class | Interface       |
| -------------------- | -------------- | --------------- |
| Constructors         | Yes            | No              |
| Instance Variables   | Yes            | Constants only  |
| Multiple Inheritance | No             | Yes             |
| Methods              | Both           | Mostly abstract |

---

# this Keyword

Current object reference.

```java
class Student {

    int age;

    Student(int age) {
        this.age = age;
    }
}
```

Meaning:

```java
this.age
```

Current object's age.

---

# super Keyword

Parent class reference.

```java
class Animal {

    void sound() {

    }
}

class Dog extends Animal {

    void sound() {

        super.sound();
    }
}
```

---

# Constructors

Called automatically during object creation.

```java
class Student {

    Student() {
        System.out.println("Created");
    }
}
```

---

# Constructor Chaining

Current constructor:

```java
this(...)
```

Parent constructor:

```java
super(...)
```

---

# Method Overloading Rules

Must differ by:

```text
Number of Parameters
OR
Parameter Types
```

Valid:

```java
add(int,int)

add(double,double)

add(int,int,int)
```

Invalid:

```java
int add(int,int)

double add(int,int)
```

Only return type differs.

---

# Method Overriding Rules

```java
Same Name
Same Parameters
```

Child provides new implementation.

Use:

```java
@Override
```

---

# Access Modifiers

| Modifier  | Same Class | Package | Subclass | World |
| --------- | ---------- | ------- | -------- | ----- |
| private   | Yes        | No      | No       | No    |
| default   | Yes        | Yes     | No       | No    |
| protected | Yes        | Yes     | Yes      | No    |
| public    | Yes        | Yes     | Yes      | Yes   |

---

# Object Class

Every Java class implicitly extends:

```java
Object
```

Methods:

```java
toString()

equals()

hashCode()

getClass()
```

---

# equals() vs ==

## ==

Compare references.

```java
a == b
```

---

## equals()

Compare contents.

```java
a.equals(b)
```

---

# Composition

HAS-A relationship.

```java
class Engine {

}

class Car {

    Engine e = new Engine();
}
```

Car HAS-A Engine.

Preferred over inheritance in many cases.

---

# Common Interview Questions

## Q1

```java
Animal a = new Dog();
```

Output of:

```java
a.sound();
```

Child version executes.

---

## Q2

Difference?

```java
Overloading
```

vs

```java
Overriding
```

Answer:

```text
Overloading → Compile Time

Overriding → Runtime
```

---

## Q3

Can abstract class have constructor?

```text
Yes
```

---

## Q4

Can interface have constructor?

```text
No
```

---

## Q5

Can we create object of abstract class?

```text
No
```

---

# Quick Interview Rules

### Encapsulation

```text
private + getters/setters
```

---

### Inheritance

```java
extends
```

---

### Interface

```java
implements
```

---

### Current Object

```java
this
```

---

### Parent Object

```java
super
```

---

### Compile Time Polymorphism

```java
Overloading
```

---

### Runtime Polymorphism

```java
Overriding
```

---

### Compare References

```java
==
```

---

### Compare Contents

```java
equals()
```

---

# OOP Summary

```text
Encapsulation → Hide Data

Inheritance → Reuse Code

Polymorphism → Multiple Behaviors

Abstraction → Hide Complexity
```

These four concepts alone account for a huge percentage of Java theory questions.
