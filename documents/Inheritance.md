# Chapter 7 — Inheritance 🧬

This is one of the most important chapters in the whole course. Let's go step by step, starting from zero.

---

## 🏠 PART 1 — What IS Inheritance?

### The Analogy First

Think about a **family**. A child inherits things from their parents — eye colour, height, maybe a talent for music. The child gets all of that **automatically**, and then adds their own unique traits on top.

In Java, **classes** work the same way. A **child class** automatically gets all the variables and methods from a **parent class**, and can then add its own stuff.

---

### The Problem Inheritance Solves

Imagine you're building a bank app. You need two types of accounts:

| SavingsAccount | CheckingAccount |
|---|---|
| account number | account number |
| balance | balance |
| name | name |
| **interest rate** | **max cheques** |
| deposit() | deposit() |
| withdraw() | withdraw() |

The highlighted items are different — everything else is **duplicated**. That's bad! If you need to fix a bug in `deposit()`, you'd have to fix it in TWO places.

**Inheritance fixes this** — put the common stuff in one parent class, let the children each just add what's unique to them.

---

### The IS-A Rule

Inheritance represents the **"IS-A"** relationship:
- A SavingsAccount **IS-A** BankAccount ✅
- A Dog **IS-A** Animal ✅
- A Dictionary **IS-A** Book ✅

If the IS-A sentence doesn't make sense, it's not inheritance (more on the alternative — "HAS-A" — soon).

---

### The Keyword: `extends`

```java
class ChildClass extends ParentClass {
    // only the NEW stuff goes here
}
```

---

### 📝 Full Runnable Example — BankAccount

```java
// ============================================
// BankAccount.java  —  Chapter 7: Inheritance
// ============================================

// ------ PARENT CLASS ------
class BankAccount {

    // These fields are common to ALL bank accounts
    protected double balance;   // 'protected' = children can see it
    protected String name;

    // Constructor
    public BankAccount(String name, double balance) {
        this.name    = name;
        this.balance = balance;
    }

    // A second constructor (no balance given → starts at 0)
    public BankAccount(String name) {
        this(name, 0);   // calls the constructor above
    }

    public void deposit(double amount) {
        if (amount >= 0)
            balance += amount;
    }

    public void withdraw(double amount) {
        if (amount >= 0 && amount <= balance)
            balance -= amount;
    }

    public double getBalance() { return balance; }
    public String getName()    { return name;    }

    public String toString() {
        return "Name: " + name + "  |  Balance: $" + balance;
    }
}


// ------ CHILD CLASS 1 ------
// SavingsAccount IS-A BankAccount
// It adds only what is unique: interestRate

class SavingsAccount extends BankAccount {

    private static double interestRate = 0.03; // 3% for everyone

    // Constructor — must call the parent constructor first!
    public SavingsAccount(String name, double balance) {
        super(name, balance); // calls BankAccount's constructor
    }

    // A new method unique to SavingsAccount
    public double getInterest() {
        return balance * interestRate;
    }

    // Override toString to ADD interest info
    public String toString() {
        return super.toString() + "  |  Interest: $" + getInterest();
    }
}


// ------ CHILD CLASS 2 ------
// CheckingAccount IS-A BankAccount
// It adds only what is unique: hasInterest flag and monthly charge

class CheckingAccount extends BankAccount {

    private boolean hasInterest;
    private static final int MONTHLY_CHARGE = 5;

    public CheckingAccount(String name, double balance, boolean hasInterest) {
        super(name, balance); // calls BankAccount's constructor
        this.hasInterest = hasInterest;
    }

    public int getMonthlyCharge() {
        return hasInterest ? MONTHLY_CHARGE : 0;
    }

    public String toString() {
        String interestInfo = hasInterest ? "Has interest (charges $5/month)"
                                          : "No interest (no monthly charge)";
        return super.toString() + "  |  " + interestInfo;
    }
}


// ------ MAIN CLASS ------
public class BankDemo {

    public static void main(String[] args) {

        SavingsAccount savings = new SavingsAccount("Alice", 5000);
        System.out.println("-- Savings Account --");
        System.out.println(savings);           // uses SavingsAccount's toString
        savings.deposit(1000);                 // inherited from BankAccount!
        System.out.println("After $1000 deposit: $" + savings.getBalance());

        System.out.println();

        CheckingAccount checking = new CheckingAccount("Bob", 2000, true);
        System.out.println("-- Checking Account --");
        System.out.println(checking);
        System.out.println("Monthly charge: $" + checking.getMonthlyCharge());
    }
}
```

**Expected Output:**
```
-- Savings Account --
Name: Alice  |  Balance: $5000.0  |  Interest: $150.0
After $1000 deposit: $6000.0

-- Checking Account --
Name: Bob  |  Balance: $2000.0  |  Has interest (charges $5/month)
Monthly charge: $5
```

---

## 🚗 PART 2 — Inheritance vs Composition (IS-A vs HAS-A)

These are two **different** ways to connect classes.

| | Relationship | Example |
|---|---|---|
| **Inheritance** | IS-A | A SavingsAccount **IS-A** BankAccount |
| **Composition** | HAS-A | A Car **HAS-A** Engine |

A Car is NOT an Engine — so we don't use `extends`. Instead, Car **contains** an Engine object as a field. That's composition. Your `Car.java` file shows this perfectly:

```java
public class Car {
    public Engine engine = new Engine();  // Car HAS-A Engine
    public Door left     = new Door();    // Car HAS-A Door
    public Door right    = new Door();
    public Wheel[] wheel = new Wheel[4];  // Car HAS-A 4 Wheels
}
```

> **Rule of thumb:** Before writing `extends`, ask yourself: "Can I say X IS-A Y with a straight face?" If not, use composition instead.

---

## 🔗 PART 3 — Class Hierarchies

Child classes can themselves be parents of other classes, forming a **tree**:

```
        Athlete
       /       \
  ProAthlete  AmateurAthlete
               /           \
   CompetitiveAthlete   RecreationalAthlete
```

The golden rule: **put shared features as HIGH as possible** in the tree. Never write the same code in two different classes if you can put it in their common parent.

---

## 🔄 PART 4 — Method Overriding

### The Analogy

Your parent taught you to make tea by boiling water and adding a teabag. You learned that method — but you *override* it by also adding milk and sugar. You have the **same task** (make tea) but **different steps**.

That's method overriding: the child **redefines** a method inherited from the parent.

### Rules for Overriding

The overriding method MUST have:
- ✅ Same **name**
- ✅ Same **parameter list**
- ✅ Same **return type**
- ✅ Same or **less restrictive** visibility
- ❌ `final` and `static` methods can NEVER be overridden

### 📝 Example

```java
class Animal {
    public void speak() {
        System.out.println("...(some animal sound)...");
    }
}

class Dog extends Animal {
    // Overrides the parent's speak()
    public void speak() {
        System.out.println("Woof!");
    }
}

class Cat extends Animal {
    public void speak() {
        System.out.println("Meow!");
    }
}

public class AnimalDemo {
    public static void main(String[] args) {
        Dog d = new Dog();
        Cat c = new Cat();
        d.speak();  // Output: Woof!
        c.speak();  // Output: Meow!
    }
}
```

---

## ⚠️ PART 5 — Overriding vs Overloading (Easy to Confuse!)

| | Overriding | Overloading |
|---|---|---|
| **Where** | Child class redefines parent's method | Same class, two methods same name |
| **Signature** | Same name + same parameters | Same name + **different** parameters |
| **Inheritance** | Requires it | Doesn't require it |

```java
// OVERLOADING — same class, different parameter types
class Printer {
    public void print(int x)    { System.out.println("int: " + x);    }
    public void print(double x) { System.out.println("double: " + x); }
    public void print(String x) { System.out.println("String: " + x); }
}

// OVERRIDING — child redefines parent's method
class Parent {
    public void greet() { System.out.println("Hello from Parent"); }
}
class Child extends Parent {
    public void greet() { System.out.println("Hello from Child"); }  // overrides
}
```

---

## 🦸 PART 6 — The `super` Keyword

### The Analogy

You're filling out a university application form. Your parent already filled in the "family address" section for you. You just need to add your own personal details on top. The `super` keyword lets the child say: *"Hey parent, you fill in your part first."*

`super` has two uses:

### Use 1: `super(...)` — Call the Parent's Constructor

```java
class Book {
    private int pages;

    public Book(int pages) {
        this.pages = pages;
    }

    public int getPages() { return pages; }
}

class Dictionary extends Book {
    private int definitions;

    public Dictionary(int pages, int definitions) {
        super(pages);               // ← MUST be the first line!
        this.definitions = definitions;
    }

    public int getDefinitions() { return definitions; }

    public double computeRatio() {
        return (double) definitions / getPages(); // use getter, not 'pages' (it's private!)
    }
}

public class DictDemo {
    public static void main(String[] args) {
        Dictionary d = new Dictionary(1500, 52500);
        System.out.println("Pages: "       + d.getPages());
        System.out.println("Definitions: " + d.getDefinitions());
        System.out.println("Ratio: "       + d.computeRatio());
    }
}
```

**Output:**
```
Pages: 1500
Definitions: 52500
Ratio: 35.0
```

> ⚠️ **Important:** `super(...)` must always be the **very first line** in the constructor. If you forget to call it and the parent has no default (no-argument) constructor, you get a **compiler error**.

### Use 2: `super.methodName()` — Call the Parent's Version of a Method

```java
class Vehicle {
    public String describe() {
        return "I am a vehicle";
    }
}

class Car extends Vehicle {
    public String describe() {
        // First get parent's description, then add our own
        return super.describe() + " — specifically, a car";
    }
}

public class VehicleDemo {
    public static void main(String[] args) {
        Car c = new Car();
        System.out.println(c.describe());
        // Output: I am a vehicle — specifically, a car
    }
}
```

---

## 🔢 PART 7 — Constructor Chaining (The Cartoon Example)

When you create a child object, Java **automatically** calls all parent constructors going up the chain, **before** running the child's code.

```java
class Art {
    Art() { System.out.println("Art constructor"); }
}

class Drawing extends Art {
    Drawing() { System.out.println("Drawing constructor"); }
}

public class Cartoon extends Drawing {
    public Cartoon() { System.out.println("Cartoon constructor"); }

    public static void main(String[] args) {
        Cartoon x = new Cartoon();
    }
}
```

**Output — always top-down:**
```
Art constructor
Drawing constructor
Cartoon constructor
```

Think of it like getting dressed: you put on underwear first, then shirt, then jacket — outermost last.

---

## 🔒 PART 8 — Member Visibility

This table is **critical** for your exams:

| Modifier | Same Class | Same Package | Child Class (any package) | Everyone Else |
|---|:---:|:---:|:---:|:---:|
| `public` | ✅ | ✅ | ✅ | ✅ |
| `protected` | ✅ | ✅ | ✅ | ❌ |
| *(default/none)* | ✅ | ✅ | ❌ | ❌ |
| `private` | ✅ | ❌ | ❌ | ❌ |

### Best Practice Rule
- Instance variables → always `private`
- Use `protected` only if child classes **must** access directly (and they're in different packages)
- Expose data through `public` getters/setters (`getX()` / `setX()`)

The `Visibility.java` vs `Visibility2.java` files in your course show exactly **why** public variables are dangerous — a subclass can accidentally modify them as a side effect.

---

## 🚫 PART 9 — No Multiple Inheritance (but Interfaces are OK)

Java **does not** allow a class to extend two classes at once:

```java
// ❌ ILLEGAL in Java
class GraduateStudent extends Student, Employee { }

// ✅ LEGAL — you CAN implement multiple interfaces
class GraduateStudent implements StudentRole, EmployeeRole { }
```

Why? Because if both `Student` and `Employee` had a field called `id`, Java wouldn't know which one to inherit.

---

## 🌍 PART 10 — The Object Class

Every single class in Java secretly extends a class called `Object`. It's the ultimate ancestor of everything.

```java
// These two are identical:
public class MyClass { }
public class MyClass extends Object { }
```

`Object` gives every class these important methods for free:
- `toString()` — returns a string representation (ugly by default, so we override it)
- `equals()` — checks if two objects are equal (compares addresses by default, so we override it)
- `clone()` — makes a copy

### Overriding `toString()`

```java
class Student {
    private String name;
    private int id;

    public Student(String name, int id) {
        this.name = name;
        this.id   = id;
    }

    // Without this, System.out.println(s) prints something ugly
    // like "Student@1b6d3586"
    public String toString() {
        return "Student[" + id + "] " + name;
    }
}

public class ObjectDemo {
    public static void main(String[] args) {
        Student s = new Student("Alice", 12345);
        System.out.println(s);        // calls toString() automatically!
        System.out.println(s.toString()); // same thing, explicit
    }
}
```

**Output:**
```
Student[12345] Alice
Student[12345] Alice
```

---

## 🔐 PART 11 — The `final` Keyword

`final` means: **"this cannot be changed."**

| Where used | What it means |
|---|---|
| `final` variable | It's a constant — value never changes |
| `final` method | Cannot be overridden in any subclass |
| `final` class | Cannot be extended (no children allowed) |

```java
public class MathConstants {

    public static final double PI = 3.14159; // constant, shared by all

    public final int mySpecialNumber;        // constant per object

    public MathConstants(int num) {
        mySpecialNumber = num;  // set once in constructor, never again
    }

    // This method can NEVER be overridden in a subclass
    public final double circleArea(double radius) {
        return PI * radius * radius;
    }

    public static void main(String[] args) {
        MathConstants m = new MathConstants(42);
        System.out.println("PI = " + PI);
        System.out.println("Area of circle r=5: " + m.circleArea(5));
        // PI = 3.14159    (error if you try to change PI)
    }
}
```

---

## 📋 CHAPTER SUMMARY

Here's everything you must remember:

| Concept | One-Line Summary |
|---|---|
| **Inheritance** | Child class gets all parent's variables & methods automatically |
| **`extends`** | The keyword to inherit |
| **IS-A vs HAS-A** | IS-A → inheritance; HAS-A → composition |
| **Method Overriding** | Child redefines parent's method (same signature, different body) |
| **`super()`** | Calls parent constructor — must be FIRST line |
| **`super.method()`** | Calls parent's version of an overridden method |
| **Constructor chain** | Always runs from top of hierarchy down |
| **`private`** | Child does NOT inherit — must use getter/setter |
| **`protected`** | Child inherits it even across packages |
| **No multiple inheritance** | Java allows only one parent class |
| **`Object` class** | Every class secretly extends it |
| **`toString()`** | Override it so `println` shows something useful |
| **`final`** | Constant variable / non-overridable method / non-extendable class |

---

## ✅ Quick Self-Check Questions

1. What keyword do you use to create a child class?
2. What is the difference between IS-A and HAS-A?
3. What does `super(name, balance)` do in a child constructor?
4. Can a child access a `private` variable from the parent directly?
5. What happens if you don't call `super()` and the parent has no default constructor?
6. What is the difference between overriding and overloading?
7. What class does every Java class secretly extend?

---

Whenever you're ready, share the **answers** to those questions or tell me which topic confused you, and we'll dig deeper with more examples! 🚀