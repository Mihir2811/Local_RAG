# Recursion — Complete Study Guide 🪆

Let's go through this chapter piece by piece, building up from the simplest idea to the most advanced.

---

## 🌍 The Big Idea — What Even Is Recursion?

**The Queue Analogy (from your slides)**

Imagine you're standing in a long line and you want to know: *"How many people are in front of me?"*

You have two choices:

**Option A (the loop way):** Walk all the way to the front and count every single person yourself. Tedious.

**Option B (the recursive way):** Tap the person directly in front of you and ask *"Hey, how many people are in front of YOU?"* That person doesn't know either, so they ask the person in front of them. This chain of asking keeps going until it reaches the person at the very front — who can answer immediately: **"Zero. Nobody is in front of me."**

Then the answer travels *back* down the line. Each person adds 1 and passes it back. By the time it reaches you, you have the full count.

That is recursion in one paragraph:
- Each person asks a **slightly smaller version** of the same question
- The person at the front is the **base case** — they can answer directly
- The answer **builds back up** as each suspended conversation resumes

> **Definition:** Recursion occurs when a thing is defined in terms of itself. A recursive method is a method that **calls itself**.

---

## ✅ The Two Ingredients Every Recursive Method Needs

Every correct recursive method must have **both** of these:

1. **Base case (stopping case)** — The situation so simple it can be answered directly, with no further recursive call.
2. **Recursive case** — The method calls itself, but on a **smaller/simpler** version of the problem.

If either is missing, things go wrong. Missing the base case? You get infinite recursion and a crash.

---

## 🔢 Part 1 — A Void Recursive Method: `writeVertical`

**The Task:** Print the digits of a number, one per line, top to bottom.
- `writeVertical(123)` should print: `1`, `2`, `3`

**The Thinking:**
- If the number has only one digit (`n < 10`), just print it. Done. ← **Base case**
- If it has more than one digit, first print everything except the last digit, then print the last digit. ← **Recursive case**

Two handy math tricks with integers:
- `n / 10` removes the last digit (e.g., `123 / 10 = 12`)
- `n % 10` gives you just the last digit (e.g., `123 % 10 = 3`)

```java
public class WriteVertical {

    public static void writeVertical(int n) {
        if (n < 10) {
            System.out.println(n);       // BASE CASE: single digit, just print it
        } else {
            writeVertical(n / 10);       // RECURSIVE CASE: print everything except last digit
            System.out.println(n % 10);  // then print the last digit
        }
    }

    public static void main(String[] args) {
        writeVertical(123);
    }
}
```

**Output:**
```
1
2
3
```

---

### 🔍 Tracing `writeVertical(123)` Step by Step

This is the part that trips people up. The key insight: **a method call doesn't finish until the call it made also finishes.**

```
writeVertical(123) starts
  123 >= 10, so enter the else:
  → calls writeVertical(12)   ← 123 is now ON HOLD, waiting
      12 >= 10, so enter the else:
      → calls writeVertical(1)   ← 12 is now ON HOLD, waiting
          1 < 10 → BASE CASE! Prints: 1
          writeVertical(1) is DONE and returns
      ← 12 resumes where it left off
      → prints 12 % 10 = 2
      writeVertical(12) is DONE and returns
  ← 123 resumes where it left off
  → prints 123 % 10 = 3
  writeVertical(123) is DONE
```

Output in order: `1`, then `2`, then `3`. ✅

---

## 🗂️ Part 2 — How the Computer Tracks This: The Stack

**The Stack of Paper Analogy**

Imagine a physical stack of blank paper sheets sitting on a desk. The rule: you can only ever read or remove the sheet on **top**.

Every time a method is called:
1. Grab a fresh sheet of paper
2. Write the method's argument and current progress on it
3. Place it on **top** of the stack

When that method makes a recursive call, it places its sheet on the stack (it's now "suspended") and grabs a new sheet for the new call. This is called **Last-In-First-Out (LIFO)** — the last sheet placed is the first one taken off.

In computer terms, each sheet is called a **stack frame** (or activation record).

Here is what the stack looks like while `writeVertical(123)` runs:

```
STACK grows DOWN as calls are made:

writeVertical(123) ← placed first, waiting for writeVertical(12)
writeVertical(12)  ← placed second, waiting for writeVertical(1)
writeVertical(1)   ← placed last — hits base case, finishes first!

Then it unwinds:
writeVertical(1)   is removed → 12 resumes, prints 2, removed → 123 resumes, prints 3, removed
```

Your computer's memory has three main areas:

```
  Heap   — objects you create with `new` live here
  Stack  — stack frames for active method calls live here
  Code   — your compiled class code
```

---

### ⚠️ Pitfall 1: Infinite Recursion

What happens if you forget the base case?

```java
// DO NOT RUN — this will crash!
public static void newWriteVertical(int n) {
    newWriteVertical(n / 10);     // recursive call...
    System.out.println(n % 10);   // ...but NO base case to stop it!
}
```

Calling `newWriteVertical(12)`:
- calls `newWriteVertical(1)`
- calls `newWriteVertical(0)`
- calls `newWriteVertical(0)` — `0/10` is still `0`!
- calls `newWriteVertical(0)`
- ... forever

The stack fills up completely → **StackOverflowError** crash.

**The lesson:** Always make sure every recursive call works on a genuinely smaller problem, and that the base case will eventually be reached.

---

### ⚠️ Pitfall 2: Stack Overflow

Even with a correct base case, if the recursion is too deep (millions of calls), the stack runs out of room. This is a **stack overflow** — a runtime crash, not a compile error.

---

## ➗ Part 3 — Recursive Methods That Return a Value

Recursion isn't only for void methods. A recursive method can return any type.

**Example: Computing Powers**

The idea: `x^n` = `x^(n-1) * x`, and `x^0 = 1` (the base case).

```java
public class PowerDemo {

    public static int power(int x, int n) {
        if (n == 0)
            return 1;                      // BASE CASE: anything to the power 0 is 1
        else
            return power(x, n - 1) * x;   // RECURSIVE CASE: smaller problem
    }

    public static void main(String[] args) {
        System.out.println("2^3 = " + power(2, 3));
        System.out.println("5^0 = " + power(5, 0));
        System.out.println("3^4 = " + power(3, 4));
    }
}
```

**Output:**
```
2^3 = 8
5^0 = 1
3^4 = 81
```

**Tracing `power(2, 3)`:**

```
power(2,3) → needs power(2,2) * 2
  power(2,2) → needs power(2,1) * 2
    power(2,1) → needs power(2,0) * 2
      power(2,0) → returns 1  ← BASE CASE
    power(2,1) → returns 1 * 2 = 2
  power(2,2) → returns 2 * 2 = 4
power(2,3) → returns 4 * 2 = 8  ✅
```

---

### 💡 "Think Recursively — Don't Trace Every Level"

For longer recursions, tracing every step gets overwhelming. Instead, check **three properties**:

1. **No infinite recursion** — Does every chain of calls eventually reach a base case?
2. **Base cases are correct** — Does each base case return the right value?
3. **Recursive cases are correct** — If we *trust* the recursive call gives the right answer for the smaller problem, does the rest of the method build the final answer correctly?

If all three pass → the method is correct. This is the same logic as mathematical induction.

---

## 🎯 Part 4 — Tail Recursion

**What is a "tail" recursive call?**

A recursive call is in **tail position** when it is the very **last thing the method does** — nothing happens after it returns.

```java
// TAIL recursive — f's recursive call is the last thing it does
int f(int x, int y) {
    if (y == 0) return x;
    return f(x * y, y - 1);   // ← nothing else happens after this
}

// NOT tail recursive — g still multiplies AFTER the call returns
int g(int x) {
    if (x == 1) return 1;
    int y = g(x - 1);
    return x * y;              // ← this multiplication happens AFTER
}
```

**Why does it matter? — Factorial example**

General (non-tail) factorial:

```java
// NOT tail recursive
public static int factorial(int n) {
    if (n == 0) return 1;
    return n * factorial(n - 1);  // must multiply AFTER the call returns
}
```

Stack for `factorial(4)`: every call must stay alive because each one still has a pending multiplication:
```
factorial(4) — waiting to multiply by 4
factorial(3) — waiting to multiply by 3
factorial(2) — waiting to multiply by 2
factorial(1) — waiting to multiply by 1
factorial(0) — returns 1
```

Now the **tail-recursive version** using an accumulator:

```java
public class FactorialDemo {

    public static int factorial(int n) {
        return fact(n, 1);           // start with result = 1
    }

    // 'result' accumulates the answer as we go
    private static int fact(int n, int result) {
        if (n == 0)
            return result;             // BASE CASE: hand back what we've built
        return fact(n - 1, n * result); // all multiplication is done BEFORE the call
    }

    public static void main(String[] args) {
        System.out.println("4! = " + factorial(4));
        System.out.println("5! = " + factorial(5));
    }
}
```

**Output:**
```
4! = 24
5! = 120
```

The key difference: all the work (`n * result`) is done **before** making the recursive call. The current stack frame is no longer needed once the call is made, so a smart compiler can throw it away and reuse that memory slot.

**Think of it like this:** in the non-tail version, every person in the line needs to hold onto the number they received, do some extra math, and then pass it on. In the tail-recursive version, everyone just passes a fully computed running total forward — nobody is left waiting.

---

## 🔍 Part 5 — Recursive Binary Search

**The Problem:** Given a **sorted** array, find a target value. Return its index, or -1 if not found.

**The Strategy:** Look at the middle element.
- If the target equals the middle → found it!
- If the target is smaller → it must be in the **left half** → search there
- If the target is larger → it must be in the **right half** → search there
- If there's nothing left to search → it's not in the array

Each recursive call eliminates roughly half the remaining search space.

```java
public class BinarySearch {

    // Searches a[first..last] for key. Array must be sorted ascending.
    public static int search(int[] a, int first, int last, int key) {

        if (first > last) {
            return -1;                             // BASE CASE 1: nothing left to search
        }

        int mid = (first + last) / 2;

        if (key == a[mid]) {
            return mid;                            // BASE CASE 2: found it!
        } else if (key < a[mid]) {
            return search(a, first, mid - 1, key); // search LEFT half
        } else {
            return search(a, mid + 1, last, key);  // search RIGHT half
        }
    }

    public static void main(String[] args) {
        int[] values = {2, 5, 8, 12, 16, 23, 38, 45, 56, 72, 91};

        System.out.println("Index of 23: " + search(values, 0, values.length - 1, 23));
        System.out.println("Index of 2:  " + search(values, 0, values.length - 1, 2));
        System.out.println("Index of 99: " + search(values, 0, values.length - 1, 99));
    }
}
```

**Output:**
```
Index of 23: 5
Index of 2:  0
Index of 99: -1
```

**Checking against the 3 properties:**

| Property | Does search() pass? |
|---|---|
| No infinite recursion | ✅ Every call either increases `first` or decreases `last`, so eventually `first > last` |
| Base cases correct | ✅ `first > last` → not found → return -1; `key == a[mid]` → found → return `mid` |
| Recursive cases correct | ✅ Array is sorted, so if `key < a[mid]`, key can only be in the left half — which is exactly where we recurse |

**Why is it fast?**

An array of 1,000 elements: binary search needs about **10 comparisons**. A plain loop checking each element: up to **1,000 comparisons**.

| Algorithm | Speed |
|---|---|
| Binary Search | O(log₂ n) — logarithmic |
| Serial/Linear Search | O(n) — linear |

---

## 🔄 Part 6 — Iterative vs Recursive

Any recursive method can be rewritten as a loop (iterative version). The iterative version typically runs a little faster and uses less memory — no stack of suspended calls to maintain. But the recursive version is often easier to read.

Here's the iterative binary search for comparison:

```java
public class BinarySearchIterative {

    public static int search(int[] a, int key) {
        int first = 0;
        int last = a.length - 1;

        while (first <= last) {
            int mid = (first + last) / 2;
            if (key == a[mid])
                return mid;          // found!
            else if (key < a[mid])
                last = mid - 1;      // throw away right half
            else
                first = mid + 1;     // throw away left half
        }
        return -1;                   // not found
    }

    public static void main(String[] args) {
        int[] values = {2, 5, 8, 12, 16, 23, 38, 45, 56, 72, 91};
        System.out.println("Index of 23: " + search(values, 23));
        System.out.println("Index of 99: " + search(values, 99));
    }
}
```

Notice `first`, `last`, and `mid` play the exact same roles — the only difference is the loop updates them directly instead of making a new recursive call.

---

## 📋 Chapter Summary Table

| Concept | One-Line Summary |
|---|---|
| **Recursion** | A method calls itself on a smaller version of the problem |
| **Base case** | The case handled directly with no further recursion — the "exit" |
| **Recursive case** | Calls itself on something smaller |
| **Stack frame** | One "sheet of paper" on the call stack holding a method's current progress |
| **Infinite recursion** | No base case is ever reached — stack overflows and program crashes |
| **3 correctness properties** | No infinite recursion; base cases correct; recursive cases correct assuming the call is correct |
| **Tail recursion** | Recursive call is the very last action — nothing pending — can be optimized/converted to a loop |
| **Binary search** | O(log n) search algorithm; halves the search space each call |
| **Iterative version** | Same logic using a loop instead of recursion — faster, less memory |

---

## ✅ Self-Check Answers (from the chapter)

**Q1:** In `writeVertical`, what is the base case and why does `n / 10` guarantee it stops?
> Base case: `n < 10` (single digit). Guarantee: every call uses `n / 10`, which makes n smaller. Any positive integer repeatedly divided by 10 will eventually become less than 10.

**Q2:** What's stored in a stack frame, and why must execution pause?
> The method's arguments and its current progress (where it was when it made the recursive call). It pauses because it cannot proceed until it knows the result of the recursive call.

**Q3:** What's missing from `newWriteVertical`?
> There is no base case. When `n` reaches 0, `0 / 10` is still 0, so it calls itself forever.

**Q4:** Is `factorial(int n) { return n == 0 ? 1 : n * factorial(n-1); }` tail recursive?
> **No.** After `factorial(n-1)` returns, there is still a multiplication `n * ...` to do. The recursive call is not the last action.

**Q5:** Which of the 3 properties relies on the array being sorted?
> **Property 3** (recursive cases correct). The reasoning "if `key < a[mid]`, key can only be in the left half" is only true because the array is sorted. Without sorting, that logic breaks down.

---

Want me to quiz you on any of this, or go deeper on any particular section?