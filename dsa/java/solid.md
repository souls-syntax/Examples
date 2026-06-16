# Java SOLID Principles Cheat Sheet

## What is SOLID?

SOLID is a set of 5 object-oriented design principles.

Goal:

```text
Maintainable Code

Flexible Code

Reusable Code

Scalable Code
```

Created by:

Robert C. Martin

---

# SOLID Overview

```text
S → Single Responsibility Principle

O → Open Closed Principle

L → Liskov Substitution Principle

I → Interface Segregation Principle

D → Dependency Inversion Principle
```

---

# S — Single Responsibility Principle (SRP)

## Definition

A class should have:

```text
One Reason To Change
```

---

## Bad Design

```text
Student
 ├── Store Student Data
 ├── Save To Database
 └── Generate Report
```

Too many responsibilities.

---

## Good Design

```text
Student
    ↓
StudentRepository
    ↓
StudentReportGenerator
```

Each class has one job.

---

## Interview Answer

```text
One Class
One Responsibility
```

---

# O — Open Closed Principle (OCP)

## Definition

Software entities should be:

```text
Open For Extension

Closed For Modification
```

---

## Idea

Instead of changing old code:

```text
Extend behavior
```

using:

```text
Inheritance

Interfaces

Polymorphism
```

---

## Example

Bad:

```text
if (shape == Circle)

if (shape == Rectangle)

if (shape == Triangle)
```

Need modification every time.

---

Good:

```text
Shape Interface
    ↓
Circle
Rectangle
Triangle
```

Add new shapes without changing existing code.

---

## Interview Answer

```text
Add New Features
Without Changing Existing Code
```

---

# L — Liskov Substitution Principle (LSP)

## Definition

A subclass should be replaceable with its parent class.

---

## Example

```java
Animal a = new Dog();
```

Should work correctly.

---

Good:

```text
Animal
    ↓
Dog
```

Dog behaves like an Animal.

---

Bad Example

```text
Bird
    ↓
Penguin
```

If Bird requires:

```java
fly()
```

Penguin breaks expectations.

---

## Interview Answer

```text
Child Must Behave Like Parent
```

---

# I — Interface Segregation Principle (ISP)

## Definition

Clients should not depend on methods they do not use.

---

## Bad

```java
interface Worker {

    work();

    eat();

    sleep();

    code();

}
```

Every implementation forced to implement everything.

---

## Good

Split interfaces.

```text
Workable

Eatable

Sleepable
```

Small focused interfaces.

---

## Interview Answer

```text
Many Small Interfaces

Better Than
One Huge Interface
```

---

# D — Dependency Inversion Principle (DIP)

## Definition

Depend on:

```text
Abstractions

NOT
Concrete Classes
```

---

## Bad

```text
OrderService
    ↓
MySQLDatabase
```

Tightly coupled.

---

## Good

```text
OrderService
    ↓
Database Interface
    ↓
MySQL

PostgreSQL

MongoDB
```

Easy replacement.

---

## Interview Answer

```text
Depend On Interfaces

Not Implementations
```

---

# Most Important Interview Example

Without DIP:

```text
Car
  ↓
DieselEngine
```

Cannot change engine.

---

With DIP:

```text
Car
 ↓
Engine Interface
 ↓
DieselEngine

ElectricEngine
```

Flexible.

---

# SOLID Visualization

```text
S
↓
One Job

O
↓
Extend Don't Modify

L
↓
Child Behaves Like Parent

I
↓
Small Interfaces

D
↓
Depend On Abstractions
```

---

# Real World Example

## E-Commerce

```text
Product
Order
Customer
```

SRP:

```text
OrderService
PaymentService
EmailService
```

Separate responsibilities.

---

OCP:

```text
PaymentMethod

CreditCard
UPI
PayPal
```

Add payment types easily.

---

LSP:

```text
PaymentMethod p =
        new UPI();
```

Should work anywhere PaymentMethod is expected.

---

ISP:

```text
Refundable

Payable

Trackable
```

Separate contracts.

---

DIP:

```text
OrderService
    ↓
PaymentGateway
    ↓
Stripe

Razorpay

PayPal
```

---

# Common Interview Questions

## Q1

What is SRP?

```text
One Class
One Responsibility
```

---

## Q2

What is OCP?

```text
Open For Extension

Closed For Modification
```

---

## Q3

What is LSP?

```text
Child Should Replace Parent
Without Breaking Behavior
```

---

## Q4

What is ISP?

```text
Small Focused Interfaces
```

---

## Q5

What is DIP?

```text
Depend On Interfaces
Not Concrete Classes
```

---

# Easy Memory Trick

```text
S
↓
Single Job

O
↓
Open To Extend

L
↓
Like Parent

I
↓
Interface Split

D
↓
Depend On Abstractions
```

---

# Interview-Friendly Summary

```text
SRP
→ One Responsibility

OCP
→ Extend Without Modifying

LSP
→ Child Can Replace Parent

ISP
→ Small Interfaces

DIP
→ Depend On Interfaces
```

---

# One-Line Summary

```text
SOLID principles help build flexible, maintainable, loosely coupled object-oriented systems.
```
