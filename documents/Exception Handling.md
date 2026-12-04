# Chapter 9 — Exception Handling 🚨

This is one of the most practical chapters in the course. Every real Java program needs this.

---

## 🌍 The Big Picture First

### The Analogy

Imagine you're at an ATM. The normal flow is: insert card → enter PIN → get cash. But things can go wrong:
- Not enough money in your account
- Card expired
- Machine out of cash

The ATM doesn't just **crash** when these happen. It **handles** each problem gracefully — shows you a message, cancels the transaction, keeps running. That's exactly what **exception handling** does in Java.

---

## ❌ PART 1 — The Old Way vs The Java Way

### The Old (Bad) Way — C style

```java
// Without exceptions, every step needs manual error checking — messy!
x.doA();
if (doA went wrong) { handle problem A; }
else {
    x.doB();
    if (doB went wrong) { handle problem B; }
    else {
        x.doC();
        if (doC went wrong) { handle problem C; }
    }
}
// Real code is buried under error checking — impossible to read!
```

### The Java Way — Clean Separation

```java
// Normal flow in try block — error handling in catch block
try {
    x.doA();
    x.doB();
    x.doC();
    // clean, readable normal flow
}
catch (ProblemA e) { handle problem A; }
catch (ProblemB e) { handle problem B; }
catch (ProblemC e) { handle problem C; }
// Error handling is completely separate — much cleaner!
```

---

## 🏗️ PART 2 — The try-catch-finally Structure

### Three Keywords to Know

| Keyword | What it does |
|---|---|
| `try` | The block where something might go wrong |
| `catch` | Handles a specific type of exception |
| `finally` | Runs **no matter what** — even if exception occurs |

---

### What Happens Step by Step

```
Scenario A — No exception thrown:
  → Execute all of try block ✅
  → Skip all catch blocks
  → Execute finally block ✅

Scenario B — Exception IS thrown:
  → Execute try block up to the line that throws ✅
  → Skip remaining lines in try ❌
  → Execute the matching catch block ✅
  → Execute finally block ✅
```

---

### 📝 Full Runnable Example — Basic try-catch-finally

```java
// ExceptionDemo.java
// Shows the full try-catch-finally flow clearly

public class ExceptionDemo {

    public static void main(String[] args) {

        System.out.println("=== Example 1: No exception ===");
        try {
            System.out.println("try: step 1");
            System.out.println("try: step 2");
            System.out.println("try: step 3  ← no exception here");
        }
        catch (ArithmeticException e) {
            System.out.println("catch: this is SKIPPED — no exception happened");
        }
        finally {
            System.out.println("finally: this ALWAYS runs");
        }
        System.out.println("After try-catch — program continues normally\n");


        System.out.println("=== Example 2: Exception thrown ===");
        try {
            System.out.println("try: step 1");
            int result = 10 / 0;             // ← EXCEPTION THROWN HERE
            System.out.println("try: step 2 ← this NEVER prints");
        }
        catch (ArithmeticException e) {
            System.out.println("catch: caught exception → " + e.getMessage());
        }
        finally {
            System.out.println("finally: this ALWAYS runs");
        }
        System.out.println("After try-catch — program still continues!\n");


        System.out.println("=== Example 3: Wrong number format ===");
        try {
            String text = "abc";
            int number = Integer.parseInt(text);    // ← throws NumberFormatException
            System.out.println("This never prints: " + number);
        }
        catch (NumberFormatException e) {
            System.out.println("catch: '" + e.getMessage() + "' is not a valid number");
        }
        finally {
            System.out.println("finally: cleanup done");
        }
    }
}
```

**Output:**
```
=== Example 1: No exception ===
try: step 1
try: step 2
try: step 3  ← no exception here
finally: this ALWAYS runs
After try-catch — program continues normally

=== Example 2: Exception thrown ===
try: step 1
catch: caught exception → / by zero
finally: this ALWAYS runs
After try-catch — program still continues!

=== Example 3: Wrong number format ===
catch: 'For input string: "abc"' is not a valid number
finally: cleanup done
```

---

## 🌳 PART 3 — The Exception Hierarchy

### The Family Tree

```
         Throwable
        /         \
     Error        Exception
      |           /        \
  (serious)  IOException   RuntimeException
  OutOfMemory  FileNotFound   /      |      \
  (don't catch)  (checked)  NullPtr  Arithmetic  ArrayIndex
                           Exception  Exception   OutOfBounds
                           (unchecked) (unchecked) (unchecked)
```

### Two Main Categories

| Type | Examples | Compiler forces you? | Caused by |
|---|---|---|---|
| **Checked** | IOException, FileNotFoundException | ✅ Yes — must catch or declare | External conditions (file missing, network down) |
| **Unchecked (RuntimeException)** | NullPointerException, ArithmeticException, ArrayIndexOutOfBoundsException | ❌ No | Programming bugs |
| **Error** | OutOfMemoryError | ❌ No (don't catch these) | Serious JVM problems |

---

## 🎯 PART 4 — Multiple catch Blocks

### The Golden Rule: **Specific before General**

Think of catch blocks like a **series of nets**. You put the finest (smallest mesh) net first to catch specific fish. The big coarse net at the bottom catches everything else.

```java
// ✅ CORRECT ORDER — specific first, general last
try {
    int result = 10 / 0;
}
catch (ArithmeticException e) {       // specific — catches divide by zero
    System.out.println("Math error: " + e.getMessage());
}
catch (RuntimeException e) {          // less specific
    System.out.println("Runtime error");
}
catch (Exception e) {                 // most general — catches EVERYTHING
    System.out.println("General error");
}
finally {
    System.out.println("Always runs");
}
```

```java
// ❌ WRONG ORDER — compiler ERROR!
// General catch before specific catch = unreachable code
catch (Exception e) { ... }           // catches EVERYTHING
catch (ArithmeticException e) { ... } // ← COMPILE ERROR — can never be reached!
```

---

### 📝 Multiple catch Example

```java
// MultiCatchDemo.java

public class MultiCatchDemo {

    public static void processInput(String[] args) {
        try {
            // Could throw NumberFormatException (if args[0] is not a number)
            // Could throw ArrayIndexOutOfBoundsException (if no args given)
            int number = Integer.parseInt(args[0]);
            int result = 100 / number;    // Could throw ArithmeticException
            System.out.println("Result: " + result);
        }
        catch (ArrayIndexOutOfBoundsException e) {
            // Most specific — no argument was given
            System.out.println("Error: Please provide a number as argument.");
        }
        catch (NumberFormatException e) {
            // Specific — argument wasn't a valid number
            System.out.println("Error: '" + e.getMessage() + "' is not a valid number.");
        }
        catch (ArithmeticException e) {
            // Specific — division by zero
            System.out.println("Error: Cannot divide by zero!");
        }
        catch (Exception e) {
            // General safety net — catches anything else
            System.out.println("Unexpected error: " + e.getMessage());
        }
        finally {
            System.out.println("Processing complete.\n");
        }
    }

    public static void main(String[] args) {

        // Test 1: no args → ArrayIndexOutOfBoundsException
        System.out.println("Test 1 — no input:");
        processInput(new String[]{});

        // Test 2: bad format → NumberFormatException
        System.out.println("Test 2 — bad format:");
        processInput(new String[]{"abc"});

        // Test 3: divide by zero → ArithmeticException
        System.out.println("Test 3 — divide by zero:");
        processInput(new String[]{"0"});

        // Test 4: works perfectly
        System.out.println("Test 4 — normal:");
        processInput(new String[]{"4"});
    }
}
```

**Output:**
```
Test 1 — no input:
Error: Please provide a number as argument.
Processing complete.

Test 2 — bad format:
Error: 'For input string: "abc"' is not a valid number.
Processing complete.

Test 3 — divide by zero:
Error: Cannot divide by zero!
Processing complete.

Test 4 — normal:
Result: 25
Processing complete.
```

---

## ⚡ PART 5 — `throw` vs `throws`

These two look similar but do **completely different things**.

| | `throw` | `throws` |
|---|---|---|
| **Used** | Inside a method body | In the method signature (header) |
| **Meaning** | "I am creating and firing an exception RIGHT NOW" | "Warning: this method MIGHT throw an exception — caller must handle it" |
| **Example** | `throw new Exception("oops");` | `public void method() throws Exception` |

### The Analogy

- `throw` = pulling the fire alarm 🔔 (the actual event)
- `throws` = the sign on the door that says "Warning: fire alarm may sound" ⚠️

---

### 📝 `throw` and `throws` Together

```java
// ThrowDemo.java

class AgeException extends Exception {
    public AgeException(String message) {
        super(message);
    }
}

class Person {

    private String name;
    private int age;

    // 'throws' in the header = warning: this method can throw AgeException
    public Person(String name, int age) throws AgeException {
        if (age < 0 || age > 150) {
            // 'throw' = actually firing the exception right now
            throw new AgeException("Invalid age: " + age
                                   + ". Age must be between 0 and 150.");
        }
        this.name = name;
        this.age  = age;
    }

    public String toString() {
        return name + " (age " + age + ")";
    }
}

public class ThrowDemo {

    public static void main(String[] args) {

        // Test 1: valid age
        try {
            Person p1 = new Person("Alice", 25);
            System.out.println("Created: " + p1);
        }
        catch (AgeException e) {
            System.out.println("Error: " + e.getMessage());
        }

        // Test 2: invalid age → exception thrown
        try {
            Person p2 = new Person("Bob", -5);
            System.out.println("Created: " + p2);  // never prints
        }
        catch (AgeException e) {
            System.out.println("Error: " + e.getMessage());
        }

        // Test 3: another invalid age
        try {
            Person p3 = new Person("Charlie", 200);
            System.out.println("Created: " + p3);  // never prints
        }
        catch (AgeException e) {
            System.out.println("Error: " + e.getMessage());
        }
    }
}
```

**Output:**
```
Created: Alice (age 25)
Error: Invalid age: -5. Age must be between 0 and 150.
Error: Invalid age: 200. Age must be between 0 and 150.
```

---

## 🏦 PART 6 — Creating Your Own Exception Classes

### The Structure

```java
// Step 1: Create your custom exception class
class InsufficientFundsException extends RuntimeException {

    // Constructor 1 — no message
    public InsufficientFundsException() {
        super("Insufficient funds");
    }

    // Constructor 2 — custom message
    public InsufficientFundsException(String message) {
        super(message);    // passes message up to Exception parent
    }
}
```

---

### 📝 Full Bank Account Example — Custom Exceptions

This matches exactly what your `BankAccount.java` file does:

```java
// BankAccountDemo.java
// Shows custom exceptions in a real-world scenario

// ---- Custom Exception 1 ----
class InsufficientFundsException extends RuntimeException {
    public InsufficientFundsException(String message) {
        super(message);
    }
}

// ---- Custom Exception 2 ----
class UnavailableTransactionException extends Exception {
    public UnavailableTransactionException(String message) {
        super(message);
    }
}

// ---- Bank Account class ----
class BankAccount {

    private double balance;
    public static boolean transactionsAvailable = true;  // system-wide flag

    public BankAccount(double initialBalance) {
        this.balance = initialBalance;
    }

    // 'throws' tells caller: be ready to handle UnavailableTransactionException
    public void deposit(double amount) throws UnavailableTransactionException {
        if (!transactionsAvailable) {
            throw new UnavailableTransactionException(
                "Deposits not available at this time. Try again later.");
        }
        balance += amount;
        System.out.println("  Deposited $" + amount
                           + " → new balance: $" + balance);
    }

    // RuntimeException → no 'throws' needed in header (unchecked)
    public void withdraw(double amount) {
        if (amount > balance) {
            throw new InsufficientFundsException(
                "Cannot withdraw $" + amount
                + ". Your balance is only $" + balance);
        }
        balance -= amount;
        System.out.println("  Withdrew $" + amount
                           + " → new balance: $" + balance);
    }

    public double getBalance() { return balance; }
}

// ---- Main Test ----
public class BankAccountDemo {

    public static void main(String[] args) {

        BankAccount account = new BankAccount(500.0);
        System.out.println("Starting balance: $" + account.getBalance() + "\n");

        // Test 1: Normal deposit — works fine
        System.out.println("Test 1: Normal deposit");
        try {
            account.deposit(200.0);
        }
        catch (UnavailableTransactionException e) {
            System.out.println("  Transaction failed: " + e.getMessage());
        }

        // Test 2: Deposit when system is down
        System.out.println("\nTest 2: Deposit when system is offline");
        BankAccount.transactionsAvailable = false;   // simulate system outage
        try {
            account.deposit(100.0);
        }
        catch (UnavailableTransactionException e) {
            System.out.println("  Transaction failed: " + e.getMessage());
        }
        BankAccount.transactionsAvailable = true;    // restore system

        // Test 3: Normal withdrawal — works fine
        System.out.println("\nTest 3: Normal withdrawal");
        try {
            account.withdraw(150.0);
        }
        catch (InsufficientFundsException e) {
            System.out.println("  Error: " + e.getMessage());
        }

        // Test 4: Overdraft → InsufficientFundsException
        System.out.println("\nTest 4: Trying to overdraft");
        try {
            account.withdraw(10000.0);
        }
        catch (InsufficientFundsException e) {
            System.out.println("  Error: " + e.getMessage());
        }

        System.out.println("\nFinal balance: $" + account.getBalance());
    }
}
```

**Output:**
```
Starting balance: $500.0

Test 1: Normal deposit
  Deposited $200.0 → new balance: $700.0

Test 2: Deposit when system is offline
  Transaction failed: Deposits not available at this time. Try again later.

Test 3: Normal withdrawal
  Withdrew $150.0 → new balance: $550.0

Test 4: Trying to overdraft
  Error: Cannot withdraw $10000.0. Your balance is only $550.0

Final balance: $550.0
```

---

## 📤 PART 7 — Passing Exceptions Up the Call Stack

### The Analogy

Imagine a junior employee finds a problem they can't fix themselves. They **pass it up** to their manager. The manager can't fix it either — passes it to the director. Eventually someone with the authority to handle it takes action.

```java
// "Passing the buck" up the call stack

class D {
    public void doWork() throws Exception {
        throw new Exception("Problem in D!");  // throws but doesn't catch
    }
}

class C {
    public void callD() throws Exception {
        new D().doWork();    // passes exception up — doesn't catch it
    }
}

class B {
    public void callC() throws Exception {
        new C().callD();     // passes exception up — doesn't catch it
    }
}

public class PassingUp {
    public static void main(String[] args) {
        try {
            new B().callC();   // exception travels up all the way here
        }
        catch (Exception e) {
            System.out.println("Finally caught it in main: " + e.getMessage());
        }
    }
}
```

**Output:**
```
Finally caught it in main: Problem in D!
```

---

## 🔁 PART 8 — Rethrowing an Exception

Sometimes you want to **partially handle** an exception and then pass it up:

```java
// RethrowDemo.java

public class RethrowDemo {

    public static void main(String[] args) throws Exception {
        try {
            throw new RuntimeException("original problem");
        }
        catch (RuntimeException e) {
            System.out.println("1st catch: I handled it partially");
            System.out.println("1st catch: now rethrowing...");
            throw e;    // rethrow to the next level
        }
        // Note: a 2nd catch after the rethrow in the SAME try would never run
        // The rethrown exception goes UP the call stack to whoever called main
    }
}
```

This matches your `BankTest.java` file exactly.

---

## 📋 PART 9 — Checked vs Unchecked — Quick Decision Guide

```
When creating your own exception, ask:
"Could this happen even if the programmer wrote perfect code?"

YES (e.g., file not found, network down)
  → extend Exception          (CHECKED — compiler forces handling)

NO (e.g., bad input from user, logical error in code)
  → extend RuntimeException   (UNCHECKED — programmer's choice)
```

---

### Exceptions and Overriding — Important Rule

When a child class overrides a method, it **can only throw the same or fewer/narrower exceptions**:

```java
class Parent {
    public void doIt() throws Exception { }
}

class Child extends Parent {
    public void doIt() throws IOException { }  // ✅ IOException is narrower than Exception
}

class GrandChild extends Child {
    public void doIt() { }                     // ✅ No exception at all — even better
}

class BadChild extends Child {
    public void doIt() throws Exception { }    // ❌ COMPILE ERROR — Exception is BROADER
}
```

---

## 📋 CHAPTER SUMMARY

| Concept | One-Line Summary |
|---|---|
| **Exception** | An object that represents something going wrong |
| **`try`** | Block of code where something might throw an exception |
| **`catch`** | Handles a specific type of exception |
| **`finally`** | Runs no matter what — even if exception occurs |
| **`throw`** | Creates and fires an exception right now |
| **`throws`** | In method header — warns callers this method can throw |
| **Specific before general** | Always put more specific catch blocks BEFORE general ones |
| **Checked exception** | Compiler forces you to handle it — extends `Exception` |
| **Unchecked exception** | Compiler doesn't force it — extends `RuntimeException` |
| **Passing the buck** | Use `throws` to push exception handling up the call stack |
| **Rethrowing** | Catch, do some work, then `throw e` again |
| **Custom exception** | Extend `Exception` or `RuntimeException`, call `super(msg)` |

---

## ✅ Quick Self-Check Questions

1. What is the difference between `throw` and `throws`?
2. What does `finally` do, and when would you use it?
3. Why must you put specific catch blocks BEFORE general ones?
4. What is the difference between a checked and unchecked exception?
5. If method D throws an exception and methods C, B don't catch it — what happens?
6. Can you catch a `RuntimeException`? Do you have to?
7. If a parent method declares `throws Exception`, what can the child's override declare?

---

Ready for the next chapter whenever you are! 🚀