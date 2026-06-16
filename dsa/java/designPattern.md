
# Java Design Patterns Cheat Sheet

## What are Design Patterns?

Design Patterns are reusable solutions to common software design problems.

Think:

```text id="p1"
Algorithm
    ↓
Solves Coding Problem

Design Pattern
    ↓
Solves Design Problem
```

Benefits:

```text id="p2"
Reusable
Maintainable
Scalable
Well-Tested
```

---

# Pattern Categories

```text id="p3"
1. Creational
2. Structural
3. Behavioral
```

---

# Creational Patterns

Concerned with:

```text id="p4"
Object Creation
```

Most Important:

```text id="p5"
Singleton
Factory
Builder
```

---

# Structural Patterns

Concerned with:

```text id="p6"
Object Relationships
```

Examples:

```text id="p7"
Adapter
Decorator
Facade
Proxy
```

---

# Behavioral Patterns

Concerned with:

```text id="p8"
Object Communication
```

Examples:

```text id="p9"
Observer
Strategy
Command
Iterator
```

---

# Singleton Pattern

## Purpose

Ensure:

```text id="p10"
Only One Object Exists
```

---

## Examples

```text id="p11"
Logger
Configuration Manager
Cache
Database Connection Manager
```

---

## Structure

```text id="p12"
Class
 ├── Private Constructor
 ├── Static Instance
 └── getInstance()
```

---

## Characteristics

```text id="p13"
Single Instance

Global Access Point

Private Constructor
```

---

## Interview Questions

### Why Constructor Private?

```text id="p14"
Prevent External Object Creation
```

---

### Problem With Basic Singleton?

```text id="p15"
Not Thread Safe
```

---

### Thread-Safe Singleton?

Use:

```text id="p16"
Synchronization

Double Checked Locking

Enum Singleton
```

---

## Best Modern Singleton

```java id="p17"
enum Singleton {

    INSTANCE;
}
```

---

# Factory Pattern

## Purpose

Create objects without exposing creation logic.

---

Instead of:

```text id="p18"
Client Creates Objects Directly
```

Use:

```text id="p19"
Factory Creates Objects
```

---

## Example

```text id="p20"
Shape
 ├── Circle
 ├── Rectangle
 └── Triangle
```

Factory decides which object to create.

---

## Benefits

```text id="p21"
Loose Coupling

Centralized Creation Logic

Supports OCP
```

---

## Interview Use Cases

```text id="p22"
JDBC Drivers

Spring Beans

Parser Creation
```

---

# Builder Pattern

## Purpose

Construct complex objects step-by-step.

---

Problem:

```text id="p23"
Too Many Constructor Parameters
```

Example:

```text id="p24"
User
 ├── name
 ├── email
 ├── age
 ├── address
 ├── phone
 └── country
```

Huge constructor becomes messy.

---

## Solution

Builder.

```text id="p25"
UserBuilder
    ↓
Build Object Gradually
```

---

## Benefits

```text id="p26"
Readable

Immutable Objects

Flexible Construction
```

---

## Real World Examples

```text id="p27"
StringBuilder

Lombok Builder

HttpRequest Builder
```

---

# Observer Pattern

## Purpose

One object notifies multiple objects when state changes.

---

Structure:

```text id="p28"
Subject
   ↓
Observers
```

---

## Example

```text id="p29"
YouTube Channel
     ↓
Subscribers

Channel Uploads
     ↓
Subscribers Notified
```

---

## Java Examples

```text id="p30"
GUI Event Listeners

Publish-Subscribe Systems

Messaging Systems
```

---

## Benefits

```text id="p31"
Loose Coupling

Event Driven Design
```

---

# Strategy Pattern

## Purpose

Choose algorithm at runtime.

---

Example:

```text id="p32"
PaymentStrategy
 ├── UPI
 ├── CreditCard
 └── PayPal
```

---

Instead of:

```text id="p33"
if-else-if-else
```

Use interchangeable strategies.

---

## Benefits

```text id="p34"
Open Closed Principle

Flexible Algorithms
```

---

# Adapter Pattern

## Purpose

Make incompatible interfaces work together.

---

Real World Example

```text id="p35"
Indian Plug
     ↓
Adapter
     ↓
US Socket
```

---

Software Example:

```text id="p36"
Legacy API
     ↓
Adapter
     ↓
New Application
```

---

# Decorator Pattern

## Purpose

Add behavior dynamically.

---

Example:

```text id="p37"
Coffee
  ↓
Milk
  ↓
Sugar
  ↓
Whipped Cream
```

Each decorator adds functionality.

---

## Benefits

```text id="p38"
Alternative To Large Inheritance Trees
```

---

# Facade Pattern

## Purpose

Provide simple interface to complex subsystem.

---

Example:

```text id="p39"
Computer.start()

internally:
CPU
RAM
Disk
BIOS
```

User sees one method.

---

## Benefits

```text id="p40"
Simplifies Usage

Reduces Complexity
```

---

# Proxy Pattern

## Purpose

Control access to object.

---

Examples:

```text id="p41"
Security Proxy

Remote Proxy

Caching Proxy
```

---

Real World:

```text id="p42"
Credit Card
    ↓
Bank Account
```

Card acts as proxy.

---

# Command Pattern

## Purpose

Encapsulate request as object.

---

Example:

```text id="p43"
Remote Control
 ├── TurnOn
 ├── TurnOff
 └── VolumeUp
```

Commands become objects.

---

## Benefits

```text id="p44"
Undo Support

Queue Operations

Scheduling
```

---

# Iterator Pattern

## Purpose

Traverse collection without exposing internals.

---

Example:

```java id="p45"
Iterator<Integer> it =
    list.iterator();
```

Methods:

```java id="p46"
hasNext()

next()
```

---

# MVC Pattern

Frequently Asked in Java Interviews.

```text id="p47"
Model
View
Controller
```

---

## Model

```text id="p48"
Data
Business Logic
```

---

## View

```text id="p49"
UI
```

---

## Controller

```text id="p50"
Handles Requests
```

---

Example:

```text id="p51"
User Clicks Button
      ↓
Controller
      ↓
Model Updated
      ↓
View Refreshed
```

---

# Pattern Selection Guide

## Need Only One Instance?

```text id="p52"
Singleton
```

---

## Need Flexible Object Creation?

```text id="p53"
Factory
```

---

## Too Many Constructor Parameters?

```text id="p54"
Builder
```

---

## Notify Multiple Objects?

```text id="p55"
Observer
```

---

## Runtime Algorithm Selection?

```text id="p56"
Strategy
```

---

## Incompatible Interfaces?

```text id="p57"
Adapter
```

---

## Add Features Dynamically?

```text id="p58"
Decorator
```

---

## Simplify Complex System?

```text id="p59"
Facade
```

---

## Control Access?

```text id="p60"
Proxy
```

---

# Most Asked Patterns in Interviews

### Tier 1

```text id="p61"
Singleton

Factory

Builder

Observer

Strategy
```

---

### Tier 2

```text id="p62"
Adapter

Decorator

Facade

Proxy
```

---

### Tier 3

```text id="p63"
Command

Iterator

MVC
```

---

# Quick Memory Trick

```text id="p64"
Singleton
    ↓
One Object

Factory
    ↓
Create Object

Builder
    ↓
Build Complex Object

Observer
    ↓
Notify Many

Strategy
    ↓
Choose Algorithm

Adapter
    ↓
Compatibility

Decorator
    ↓
Add Features

Facade
    ↓
Simplify

Proxy
    ↓
Control Access
```

---

# 90% Interview Patterns

```text id="p65"
Singleton
Factory
Builder
Observer
Strategy
```

If you thoroughly understand these five, you'll answer most Java design pattern interview questions.

---

# One-Line Summary

```text id="p66"
Design Patterns are proven, reusable solutions to recurring software design problems that improve flexibility, maintainability, and scalability.
```
