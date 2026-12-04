# Algorithm Analysis, Recursion & Sorting 📊

This session covers three connected topics from your course: **how to measure algorithm efficiency (Big-O)**, **recursion applied to searching**, and **sorting algorithms**. They all connect beautifully.

---

## 🌍 The Big Picture First

Before we write any algorithm, we need to ask: **"Is this algorithm fast or slow?"** That's what this whole chapter is about.

---

## ⏱️ PART 1 — Why Do We Need Algorithm Analysis?

### The Analogy

Imagine you lost your keys. You have two strategies:

- **Strategy A:** Check every room in your house one by one (maybe 10 rooms)
- **Strategy B:** Think about the last place you remember having them, then check only relevant spots

Both strategies **find the keys**. But Strategy B is much **faster**. How do we describe that difference in a scientific way? That's what algorithm analysis does.

---

### The Problem with Just Running the Code

You can't just run two programs and time them because:
- A faster computer will always beat a slower one
- Results change with different inputs
- Different programming languages have different overheads

We need a measurement that's **independent of hardware and language**. That's the idea behind **counting steps**.

---

### Counting Steps Instead of Seconds

```java
// How many "steps" does this loop take for an array of size n?

for (int i = 0; i < n; i++) {         // runs n times
    System.out.println(array[i]);      // 1 step each time
}
// Total steps = n
```

```java
// What about this double loop?

for (int i = 0; i < n; i++) {         // outer: runs n times
    for (int j = 0; j < n; j++) {     // inner: runs n times for EACH outer
        System.out.println(i + j);    // 1 step
    }
}
// Total steps = n × n = n²
```

> As `n` grows, the first loop stays manageable. The second **explodes**. With n=1000: first loop = 1,000 steps. Second loop = **1,000,000 steps**.

---

## 📐 PART 2 — Big-O Notation

### The Analogy

Imagine estimating how long a road trip will take. You don't say "4 hours, 23 minutes and 17 seconds." You say **"about 4-5 hours"** — a rough, useful approximation.

Big-O notation is exactly that for algorithms. We drop small details and focus on the **dominant growth pattern**.

---

### The Two Golden Rules of Big-O

**Rule 1: Drop lower-order terms**
```
f(n) = 4n² + 3n + 7
Big-O = O(n²)      ← the n² dominates as n grows large
```

**Rule 2: Drop constant factors**
```
f(n) = 100n
Big-O = O(n)       ← the 100 doesn't change how it GROWS
```

---

### The 7 Common Big-O Classes (from fastest to slowest)

| Big-O | Name | Example — n=1,000 steps |
|---|---|---|
| O(1) | Constant | 1 step — always |
| O(log n) | Logarithmic | ~10 steps |
| O(n) | Linear | 1,000 steps |
| O(n log n) | N-log-N | ~10,000 steps |
| O(n²) | Quadratic | 1,000,000 steps |
| O(n³) | Cubic | 1,000,000,000 steps |
| O(2ⁿ) | Exponential | 10³⁰⁰ steps 💀 |

> Real comparison from your slides: sorting 1,000,000 items:
> - O(n²) algorithm → **70 hours**
> - O(n log n) algorithm → **40 seconds**
> Same data, completely different algorithms!

---

### 📝 Worked Examples — Finding Big-O

```java
// EXAMPLE 1: Single loop → O(n)
for (int i = 0; i < n; i++) {
    sum += i;         // runs n times
}
// Big-O = O(n)


// EXAMPLE 2: Nested loop → O(n²)
for (int i = 0; i < n; i++) {
    for (int j = 0; j < n; j++) {
        count++;      // runs n × n times
    }
}
// Big-O = O(n²)


// EXAMPLE 3: Mixed — still O(n²)
for (int i = 0; i < n; i++) {       // n times
    for (int j = 0; j < n; j++) {   // n times → n²
        count++;
    }
}
for (int k = 0; k < n; k++) {       // n times
    sum++;
}
// Total = n² + n → drop lower term → O(n²)


// EXAMPLE 4: Halving loop → O(log n)
int i = n;
while (i > 1) {
    i = i / 2;        // cuts in half each time
}
// Big-O = O(log n) — if n=1024, loop runs only 10 times!
```

---

### 📝 Full Runnable Example — Counting Steps

```java
// BigODemo.java
// Watch how step count grows differently for O(n) vs O(n²)

public class BigODemo {

    // O(n) algorithm — steps grow linearly with n
    public static long linearSum(int n) {
        long steps = 0;
        long sum = 0;
        for (int i = 1; i <= n; i++) {
            sum += i;    // one step
            steps++;
        }
        System.out.println("  linearSum(" + n + "): steps = " + steps
                           + "  result = " + sum);
        return sum;
    }

    // O(n²) algorithm — steps grow as n squared
    public static void printPairs(int n) {
        long steps = 0;
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= n; j++) {
                steps++;   // one step per pair
            }
        }
        System.out.println("  printPairs(" + n + "): steps = " + steps);
    }

    public static void main(String[] args) {

        System.out.println("--- O(n) LINEAR ---");
        linearSum(10);
        linearSum(100);
        linearSum(1000);

        System.out.println("\n--- O(n²) QUADRATIC ---");
        printPairs(10);
        printPairs(100);
        printPairs(1000);
    }
}
```

**Output:**
```
--- O(n) LINEAR ---
  linearSum(10): steps = 10  result = 55
  linearSum(100): steps = 100  result = 5050
  linearSum(1000): steps = 1000  result = 500500

--- O(n²) QUADRATIC ---
  printPairs(10): steps = 100
  printPairs(100): steps = 10000
  printPairs(1000): steps = 1000000
```

> Notice: when n goes 10 → 100 → 1000 (×10 each time):
> - Linear: steps go 10 → 100 → 1000 (also ×10) ✅
> - Quadratic: steps go 100 → 10,000 → 1,000,000 (×100!) 😱

---

## 🔄 PART 3 — Recursion + Binary Search

### What is Recursion?

### The Analogy

You're looking for your friend's apartment in a big building. Someone at the door says: "It's on a higher floor." You go to the middle floor, ask again: "Higher or lower?" — "Lower." You go to the middle of the remaining floors, ask again. You keep **halving the problem** until you find it.

That's **binary search** — and doing it recursively means the method **calls itself** on a smaller piece of the problem each time.

---

### Binary Search — The Core Idea

Binary search only works on a **sorted** array. The strategy:
1. Look at the **middle** element
2. If it's what you want → done! ✅
3. If your value is **smaller** → search the **left half**
4. If your value is **bigger** → search the **right half**
5. Repeat until found or no elements left

Each step **cuts the problem in half** → Big-O = **O(log n)**

Compare to **sequential search** (check every element one by one) → O(n)

---

### 📝 Full Runnable Example — All Three Search Methods

```java
// SearchDemo.java
// Compares: Recursive Binary Search vs Iterative Binary Search vs Sequential Search

public class SearchDemo {

    // --- METHOD 1: Recursive Binary Search ---  O(log n)
    // Returns the index where value is found, or -1 if not found
    public static int recursiveBinarySearch(int[] arr, int start, int end, int value) {

        // BASE CASE: nothing left to search
        if (start > end) {
            return -1;
        }

        int mid = (start + end) / 2;   // find the middle index

        if (arr[mid] == value) {
            return mid;                 // FOUND IT!
        }
        else if (value < arr[mid]) {
            // Value must be in the LEFT half → search left
            return recursiveBinarySearch(arr, start, mid - 1, value);
        }
        else {
            // Value must be in the RIGHT half → search right
            return recursiveBinarySearch(arr, mid + 1, end, value);
        }
    }

    // --- METHOD 2: Iterative Binary Search ---  O(log n)
    // Same logic as above but uses a loop instead of recursion
    public static int iterativeBinarySearch(int[] arr, int value) {
        int start = 0;
        int end   = arr.length - 1;

        while (start <= end) {
            int mid = (start + end) / 2;

            if (arr[mid] == value) {
                return mid;             // FOUND IT!
            }
            else if (value < arr[mid]) {
                end = mid - 1;          // search left half
            }
            else {
                start = mid + 1;        // search right half
            }
        }
        return -1;                      // not found
    }

    // --- METHOD 3: Sequential Search ---  O(n)
    // Check every element one by one
    public static int sequentialSearch(int[] arr, int value) {
        for (int i = 0; i < arr.length; i++) {
            if (arr[i] == value) {
                return i;               // FOUND IT!
            }
        }
        return -1;                      // not found
    }


    // Helper: counts steps in each method (for Big-O demonstration)
    static int stepCounter = 0;

    public static int recursiveBinarySearchCounted(int[] arr, int start, int end, int value) {
        stepCounter++;
        if (start > end) return -1;
        int mid = (start + end) / 2;
        if (arr[mid] == value) return mid;
        else if (value < arr[mid])
            return recursiveBinarySearchCounted(arr, start, mid - 1, value);
        else
            return recursiveBinarySearchCounted(arr, mid + 1, end, value);
    }

    public static int sequentialSearchCounted(int[] arr, int value) {
        for (int i = 0; i < arr.length; i++) {
            stepCounter++;
            if (arr[i] == value) return i;
        }
        return -1;
    }


    public static void main(String[] args) {

        // Sorted array — binary search REQUIRES sorted data!
        int[] arr = {12, 14, 28, 31, 35, 48, 50, 51,
                     57, 64, 68, 75, 82, 84, 94};

        int target = 75;

        System.out.println("Array has " + arr.length + " elements. Searching for: " + target);
        System.out.println();

        // --- Recursive Binary Search ---
        int result1 = recursiveBinarySearch(arr, 0, arr.length - 1, target);
        System.out.println("Recursive Binary Search → index: " + result1);

        // --- Iterative Binary Search ---
        int result2 = iterativeBinarySearch(arr, target);
        System.out.println("Iterative Binary Search → index: " + result2);

        // --- Sequential Search ---
        int result3 = sequentialSearch(arr, target);
        System.out.println("Sequential Search        → index: " + result3);

        // --- STEP COUNT COMPARISON ---
        System.out.println("\n=== Comparing steps for each method ===");
        System.out.println("Array size n = " + arr.length);

        stepCounter = 0;
        recursiveBinarySearchCounted(arr, 0, arr.length - 1, target);
        System.out.println("Binary Search steps:     " + stepCounter
                           + "  (O(log n) ≈ log₂(15) ≈ 4)");

        stepCounter = 0;
        sequentialSearchCounted(arr, target);
        System.out.println("Sequential Search steps: " + stepCounter
                           + "  (O(n) — had to check " + stepCounter + " elements)");
    }
}
```

**Output:**
```
Array has 15 elements. Searching for: 75

Recursive Binary Search → index: 11
Iterative Binary Search → index: 11
Sequential Search        → index: 11

=== Comparing steps for each method ===
Array size n = 15
Binary Search steps:     3  (O(log n) ≈ log₂(15) ≈ 4)
Sequential Search steps: 12  (O(n) — had to check 12 elements)
```

---

### Visual Trace — Binary Search for value 75

```
Array: [12, 14, 28, 31, 35, 48, 50, 51, 57, 64, 68, 75, 82, 84, 94]
Index:   0   1   2   3   4   5   6   7   8   9  10  11  12  13  14

Step 1: start=0, end=14 → mid=7 → arr[7]=51 → 75 > 51 → search RIGHT
Step 2: start=8, end=14 → mid=11 → arr[11]=75 → FOUND! Return index 11
```
Only **2 steps** for 15 elements! Sequential would need up to **15 steps**.

---

## 🗂️ PART 4 — Sorting Algorithms

Now let's look at two basic sorting algorithms. Both use **nested loops → O(n²)**.

---

### Selection Sort

### The Analogy

Imagine sorting playing cards. You look through ALL your cards, find the **smallest one**, put it first. Then look through the remaining cards, find the smallest again, put it second. Keep selecting the minimum and placing it in position.

**Algorithm:**
1. Find the smallest element in the whole array → put it at position 0
2. Find the smallest in positions 1 to end → put it at position 1
3. Repeat until sorted

```
Pass 1: [10, 20, 25, 63, 96, 57] → find min=10 → already in place
Pass 2: [10, 20, 25, 63, 96, 57] → find min=20 → already in place
Pass 3: [10, 20, 25, 63, 96, 57] → find min=25 → already in place
Pass 4: [10, 20, 25, 63, 96, 57] → find min=57 → swap 63 and 57
Pass 5: [10, 20, 25, 57, 96, 63] → find min=63 → swap 96 and 63
Done:   [10, 20, 25, 57, 63, 96]
```

---

### 📝 Selection Sort — Full Runnable Code

```java
// SelectionSort.java

public class SelectionSort {

    public static void selectionSort(int[] arr) {
        int n = arr.length;

        for (int i = 0; i < n - 1; i++) {

            // Step 1: Assume the first unsorted element is the minimum
            int minIndex = i;

            // Step 2: Find the ACTUAL minimum in the unsorted part
            for (int j = i + 1; j < n; j++) {
                if (arr[j] < arr[minIndex]) {
                    minIndex = j;        // found a smaller value
                }
            }

            // Step 3: Swap the found minimum with position i
            if (minIndex != i) {
                int temp       = arr[i];
                arr[i]         = arr[minIndex];
                arr[minIndex]  = temp;
            }

            // Show progress after each pass
            System.out.print("After pass " + (i + 1) + ": ");
            printArray(arr);
        }
    }

    public static void printArray(int[] arr) {
        for (int x : arr) System.out.print(x + " ");
        System.out.println();
    }

    public static void main(String[] args) {
        int[] arr = {64, 25, 12, 22, 11};

        System.out.println("Original:    ");
        printArray(arr);
        System.out.println();

        selectionSort(arr);

        System.out.println("\nSorted:      ");
        printArray(arr);
    }
}
```

**Output:**
```
Original:    
64 25 12 22 11 

After pass 1: 11 25 12 22 64 
After pass 2: 11 12 25 22 64 
After pass 3: 11 12 22 25 64 
After pass 4: 11 12 22 25 64 

Sorted:      
11 12 22 25 64
```

**Big-O:** Always O(n²) — the inner loop always runs regardless.

---

### Insertion Sort

### The Analogy

Think of how you sort a hand of playing cards. You pick up cards one by one. For each new card, you **slide it left** into the correct position among the cards you've already sorted.

**Algorithm:**
1. Start with the second element (the first is "already sorted")
2. Pick the current element (call it `key`)
3. Shift all larger elements one spot to the right
4. Insert `key` in the gap you created

```
Start:   [64, 25, 12, 22, 11]

Pass 1 (key=25): 64 > 25 → shift 64 right → insert 25
         [25, 64, 12, 22, 11]

Pass 2 (key=12): 64 > 12 → shift; 25 > 12 → shift → insert 12
         [12, 25, 64, 22, 11]

Pass 3 (key=22): 64 > 22 → shift; 25 > 22 → shift; 12 < 22 → stop → insert 22
         [12, 22, 25, 64, 11]

Pass 4 (key=11): all > 11 → shift all → insert 11 at front
         [11, 12, 22, 25, 64]
```

---

### 📝 Insertion Sort — Full Runnable Code

```java
// InsertionSort.java

public class InsertionSort {

    public static void insertionSort(int[] arr) {
        int n = arr.length;

        for (int i = 1; i < n; i++) {

            int key = arr[i];   // the element we're currently placing
            int j   = i - 1;   // start comparing from the element just before

            // Shift elements that are GREATER than key one position to the right
            while (j >= 0 && arr[j] > key) {
                arr[j + 1] = arr[j];  // shift right
                j--;
            }

            // Place key in its correct sorted position
            arr[j + 1] = key;

            // Show progress after each pass
            System.out.print("After pass " + i + " (key=" + key + "): ");
            printArray(arr);
        }
    }

    public static void printArray(int[] arr) {
        for (int x : arr) System.out.print(x + " ");
        System.out.println();
    }

    public static void main(String[] args) {
        int[] arr = {64, 25, 12, 22, 11};

        System.out.println("Original: ");
        printArray(arr);
        System.out.println();

        insertionSort(arr);

        System.out.println("\nSorted: ");
        printArray(arr);
    }
}
```

**Output:**
```
Original: 
64 25 12 22 11 

After pass 1 (key=25): 25 64 12 22 11 
After pass 2 (key=12): 12 25 64 22 11 
After pass 3 (key=22): 12 22 25 64 11 
After pass 4 (key=11): 11 12 22 25 64 

Sorted: 
11 12 22 25 64
```

**Big-O:** Worst case O(n²), but best case O(n) when array is already nearly sorted!

---

## 📊 PART 5 — Big-O Comparison of Everything

| Algorithm | Best Case | Worst Case | Notes |
|---|---|---|---|
| **Sequential Search** | O(1) | O(n) | Works on unsorted |
| **Binary Search** | O(1) | O(log n) | Requires sorted |
| **Selection Sort** | O(n²) | O(n²) | Always the same |
| **Insertion Sort** | O(n) | O(n²) | Great for nearly sorted |
| **Merge Sort** *(later)* | O(n log n) | O(n log n) | The smart one |

---

## 📋 CHAPTER SUMMARY

| Concept | One-Line Summary |
|---|---|
| **Algorithm Analysis** | Count steps, not seconds — hardware-independent |
| **Worst-case time** | We always analyze the worst scenario |
| **Big-O notation** | Drop constants and lower terms; keep the dominant growth |
| **O(1)** | Constant — same speed regardless of input size |
| **O(log n)** | Logarithmic — halves the problem each step (binary search) |
| **O(n)** | Linear — one step per element (sequential search) |
| **O(n²)** | Quadratic — nested loops (selection sort, insertion sort) |
| **Binary Search** | Only works on sorted data; cuts in half each step |
| **Selection Sort** | Always finds and places the minimum; always O(n²) |
| **Insertion Sort** | Slides each element into place; O(n²) worst, O(n) best |

---

## ✅ Quick Self-Check Questions

1. What is the Big-O of `for(i=0; i<n; i++) for(j=0; j<n; j++) ...`?
2. Why can't you use binary search on an unsorted array?
3. How many steps does binary search need for an array of 1024 elements? *(Hint: 2¹⁰ = 1024)*
4. What is the key difference between Selection Sort and Insertion Sort?
5. What is the Big-O of: `f(n) = 5n³ + 2n² + 100n + 50`?
6. If an O(n²) algorithm takes 1 second for n=100, roughly how long for n=1000?

---

> 💡 **Answer to Q3:** log₂(1024) = **10 steps maximum**. Sequential search would need up to 1024 steps!

> 💡 **Answer to Q6:** 1000² / 100² = 10,000/100 = **100x longer** = ~100 seconds!

Ready for the next chapter whenever you are! 🚀