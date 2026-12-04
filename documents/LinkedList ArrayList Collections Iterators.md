# Complete Study Guide for Your Finals 🎓

This covers every topic from your files. Let me walk through each one step by step.

---

## 📦 TOPIC 1: ArrayList

### The Analogy
Think of an **ArrayList** like a **shopping list on paper that can grow**. Unlike a regular array (which has a fixed size, like a box with fixed slots), an ArrayList can keep adding more items automatically.

### Key Methods to Know

| Method | What it does |
|---|---|
| `add(item)` | Adds to the end |
| `add(index, item)` | Inserts at a position |
| `get(index)` | Gets item at position |
| `set(index, item)` | Replaces item at position |
| `remove(index)` | Removes item at position |
| `size()` | How many items |
| `indexOf(item)` | Finds position of item |

### Runnable Example (from your Beatles.java)

```java
import java.util.ArrayList;

public class ArrayListStudy {
    public static void main(String[] args) {

        // Step 1: Create an ArrayList that holds Strings
        // Think: "Make a new shopping list"
        ArrayList<String> band = new ArrayList<String>();

        // Step 2: Add items (they go to the END, like writing at bottom of list)
        band.add("Paul");
        band.add("Pete");   // wrong Pete! needs to be replaced
        band.add("John");
        band.add("George");
        System.out.println(band); // [Paul, Pete, John, George]

        // Step 3: Find where Pete is, then remove him
        int location = band.indexOf("Pete"); // location = 1
        band.remove(location);
        System.out.println(band); // [Paul, John, George]

        // Step 4: get() - read item at a position (0-based index!)
        System.out.println("At index 1: " + band.get(1)); // John

        // Step 5: add(index, item) - insert at a specific spot
        band.add(2, "Ringo"); // insert Ringo at position 2
        System.out.println(band); // [Paul, John, Ringo, George]

        // Step 6: size() - how many members?
        System.out.println("Size: " + band.size()); // 4
    }
}
```

### For-Each Loop with ArrayList
```java
// The "for-each" loop — reads every item one by one
// Think: "For every name on my list, print it"
for (String member : band) {
    System.out.println(member);
}
```

### ArrayList with User Input (from your ArrayListDemo.java)
```java
import java.util.ArrayList;
import java.util.Scanner;

public class ToDoListDemo {
    public static void main(String[] args) {
        // 20 is just a "hint" of initial capacity — it still grows if needed
        ArrayList<String> toDoList = new ArrayList<String>(20);
        Scanner keyboard = new Scanner(System.in);
        boolean done = false;

        while (!done) {
            System.out.println("Input an entry:");
            String next = keyboard.nextLine();
            toDoList.add(next);

            System.out.print("More items? (yes/no): ");
            String answer = keyboard.nextLine();
            if (!answer.equalsIgnoreCase("yes"))
                done = true;
        }

        // Print all items
        for (String entry : toDoList)
            System.out.println(entry);
    }
}
```

---

## 🔧 TOPIC 2: Generics

### The Analogy
A **generic class** is like a **reusable container box**. You write the box once, but then you can say "this box holds apples" or "this box holds books" — it works for any type!

Without generics, you'd need to write a separate `StringPair`, `IntegerPair`, `DoublePair`... With generics, you write `Pair<T>` once and reuse it for everything.

### Part A: Generic Class

The `<T>` is a **placeholder** — it means "whatever type the user chooses."

```java
// A generic class that holds a PAIR of two items of the same type
// T is just a name — it means "some type, to be decided later"
public class Pair<T> {
    private T first;   // could be String, Integer, anything!
    private T second;

    // Constructor
    public Pair(T firstItem, T secondItem) {
        first = firstItem;
        second = secondItem;
    }

    public T getFirst()  { return first; }
    public T getSecond() { return second; }

    public void setFirst(T newFirst)   { first = newFirst; }
    public void setSecond(T newSecond) { second = newSecond; }

    // toString so we can print it
    public String toString() {
        return "first: " + first + "\nsecond: " + second;
    }

    // equals — compares both items
    public boolean equals(Object otherObject) {
        if (otherObject == null) return false;
        if (getClass() != otherObject.getClass()) return false;
        Pair<T> otherPair = (Pair<T>) otherObject;
        return first.equals(otherPair.first) && second.equals(otherPair.second);
    }
}
```

### Using the Generic Pair Class

```java
public class PairDemo {
    public static void main(String[] args) {

        // Using Pair with Strings
        Pair<String> words = new Pair<String>("Happy", "Day");
        System.out.println(words.getFirst());  // Happy
        System.out.println(words.getSecond()); // Day

        // Using SAME Pair class with Integers — no new code needed!
        Pair<Integer> numbers = new Pair<Integer>(42, 24);
        System.out.println(numbers.getFirst());  // 42
        System.out.println(numbers.getSecond()); // 24

        // Testing equals
        Pair<String> guess = new Pair<String>("Happy", "Day");
        System.out.println(words.equals(guess)); // true (same order!)
    }
}
```

### Part B: Two Different Type Parameters

What if the two items in a pair are **different types**? Use `<T1, T2>`:

```java
// A pair where first and second can be DIFFERENT types
public class TwoTypePair<T1, T2> {
    private T1 first;
    private T2 second;

    public TwoTypePair(T1 firstItem, T2 secondItem) {
        first = firstItem;
        second = secondItem;
    }

    public T1 getFirst()  { return first; }
    public T2 getSecond() { return second; }
    public void setFirst(T1 newFirst)   { first = newFirst; }
    public void setSecond(T2 newSecond) { second = newSecond; }

    public String toString() {
        return "first: " + first + "\nsecond: " + second;
    }
}
```

```java
public class TwoTypePairDemo {
    public static void main(String[] args) {
        // A TV show (String) paired with a rating (Integer)
        TwoTypePair<String, Integer> rating =
            new TwoTypePair<String, Integer>("The Car Guys", 8);

        System.out.println("Show: " + rating.getFirst());   // The Car Guys
        System.out.println("Rating: " + rating.getSecond()); // 8

        // Update the rating
        rating.setSecond(10);
        System.out.println("New rating: " + rating.getSecond()); // 10
    }
}
```

### Part C: Generic Methods

A **generic method** is a method that can work on any type — you put `<E>` before the return type.

```java
public class GenericMethodDemo {

    // This ONE method works for Integer[], Double[], Character[] — any type!
    // <E> before void means "E is a type parameter for this method"
    public static <E> void printArray(E[] inputArray) {
        for (E element : inputArray)
            System.out.print(element + " ");
        System.out.println();
    }

    public static void main(String[] args) {
        Integer[]   intArr  = { 1, 2, 3, 4, 5 };
        Double[]    dblArr  = { 1.1, 2.2, 3.3 };
        Character[] chrArr  = { 'H', 'I' };

        printArray(intArr); // 1 2 3 4 5
        printArray(dblArr); // 1.1 2.2 3.3
        printArray(chrArr); // H I
    }
}
```

### Part D: Overloading vs Generics — What's the Difference?

**Overloading** = writing the **same method name multiple times** for different types. Same result, more code.

```java
// Without generics — 3 separate methods that do the EXACT SAME THING
public static void printArray(Integer[] a) { for (Integer e : a) System.out.print(e + " "); }
public static void printArray(Double[]  a) { for (Double  e : a) System.out.print(e + " "); }
public static void printArray(Character[]a) { for (Character e : a) System.out.print(e + " "); }
```

**With generics** — write it **once**, works for all:
```java
public static <E> void printArray(E[] a) { for (E e : a) System.out.print(e + " "); }
```

> 💡 **Rule of thumb**: If multiple methods have the same body but only differ in type, use generics instead!

### Part E: Bounded Type Parameter — `T extends SomeClass`

This restricts what types are allowed:

```java
// T extends Object means T must be Object or a subclass of Object
// (In Java, everything is a subclass of Object, so this is not very restrictive)
public class Sample<T extends Object> {
    private T data;
    public void setData(T newData) { data = newData; }
    public T getData() { return data; }
}
```

```java
public class SampleDemo {
    public static void main(String[] args) {
        Sample<String> s = new Sample<String>();
        s.setData("Hello!");
        System.out.println(s.getData()); // Hello!

        Sample<Integer> n = new Sample<Integer>();
        n.setData(99);
        System.out.println(n.getData()); // 99
    }
}
```

### Part F: Inheritance with Generic Classes (UnorderedPair)

`UnorderedPair` **extends** `Pair<T>` — it inherits everything from Pair but overrides `equals()` so that order doesn't matter.

```java
// UnorderedPair: "peanuts + beer" == "beer + peanuts"
public class UnorderedPair<T> extends Pair<T> {

    public UnorderedPair(T firstItem, T secondItem) {
        setFirst(firstItem);   // using parent's setters
        setSecond(secondItem);
    }

    // Override equals to allow EITHER order
    public boolean equals(Object otherObject) {
        if (otherObject == null) return false;
        if (getClass() != otherObject.getClass()) return false;

        UnorderedPair<T> otherPair = (UnorderedPair<T>) otherObject;

        // Match in SAME order OR REVERSED order
        return (getFirst().equals(otherPair.getFirst())  && getSecond().equals(otherPair.getSecond()))
            || (getFirst().equals(otherPair.getSecond()) && getSecond().equals(otherPair.getFirst()));
    }

    public static void main(String[] args) {
        UnorderedPair<String> p1 = new UnorderedPair<String>("peanuts", "beer");
        UnorderedPair<String> p2 = new UnorderedPair<String>("beer", "peanuts");

        System.out.println(p1.equals(p2)); // true! order doesn't matter
    }
}
```

---

## 🔗 TOPIC 3: Linked Lists

### The Analogy
A linked list is like a **treasure hunt**. Each clue (node) tells you two things: the treasure at this location, and **where to find the next clue**. You can only go forward by following the chain.

### Building Block: The Node

```
[ "Apples" | --> ] --> [ "Bananas" | --> ] --> [ "Cantaloupe" | null ]
     head                                              (last node, points to nothing)
```

Each box = one **Node** with:
- `data` = the value stored
- `link` = arrow pointing to the next node (`null` if it's the last)

### A Simple Linked List from Scratch

```java
public class MyLinkedList {

    // ---- Inner Node class (lives INSIDE MyLinkedList) ----
    private class Node {
        private String item;  // the actual data
        private Node link;    // arrow to next node

        public Node(String newItem, Node linkValue) {
            item = newItem;
            link = linkValue;
        }
    }

    // ---- The only instance variable: head (points to first node) ----
    private Node head;

    // Constructor: empty list
    public MyLinkedList() {
        head = null;
    }

    // ADD to the START — new node points to old head, then becomes new head
    // Analogy: putting a new page at the FRONT of a document
    public void addToStart(String itemName) {
        head = new Node(itemName, head);
        //            new item    old head becomes "next"
    }

    // DELETE the first node — just move head forward
    public boolean deleteHeadNode() {
        if (head != null) {
            head = head.link; // skip the first node
            return true;
        }
        return false;
    }

    // COUNT nodes — walk the chain, counting each one
    public int size() {
        int count = 0;
        Node position = head;
        while (position != null) {
            count++;
            position = position.link; // move to next
        }
        return count;
    }

    // CHECK if item exists
    public boolean contains(String item) {
        Node position = head;
        while (position != null) {
            if (position.item.equals(item))
                return true;
            position = position.link;
        }
        return false;
    }

    // PRINT all items
    public void outputList() {
        Node position = head;
        while (position != null) {
            System.out.println(position.item);
            position = position.link;
        }
    }

    public static void main(String[] args) {
        MyLinkedList list = new MyLinkedList();

        list.addToStart("Apples");     // list: [Apples]
        list.addToStart("Bananas");    // list: [Bananas, Apples]
        list.addToStart("Cantaloupe"); // list: [Cantaloupe, Bananas, Apples]

        System.out.println("Size: " + list.size()); // 3
        list.outputList();

        System.out.println("Has Bananas? " + list.contains("Bananas")); // true

        list.deleteHeadNode(); // remove Cantaloupe
        list.outputList();     // Bananas, Apples
    }
}
```

### Generic Linked List (LinkedList3)

Same idea, but now it can hold **any type** using `<T>`:

```java
public class GenericLinkedList<T> {

    private class Node<T> {
        private T data;
        private Node<T> link;

        public Node(T newData, Node<T> linkValue) {
            data = newData;
            link = linkValue;
        }
    }

    private Node<T> head;

    public GenericLinkedList() { head = null; }

    public void addToStart(T itemData) {
        head = new Node<T>(itemData, head);
    }

    public void outputList() {
        Node<T> position = head;
        while (position != null) {
            System.out.println(position.data);
            position = position.link;
        }
    }

    public static void main(String[] args) {
        // Now works with ANY type!
        GenericLinkedList<String> names = new GenericLinkedList<String>();
        names.addToStart("Alice");
        names.addToStart("Bob");
        names.outputList(); // Bob, Alice

        GenericLinkedList<Integer> numbers = new GenericLinkedList<Integer>();
        numbers.addToStart(10);
        numbers.addToStart(20);
        numbers.outputList(); // 20, 10
    }
}
```

---

## 🔄 TOPIC 4: Doubly Linked List

### The Analogy
A regular linked list is like a **one-way street** — you can only go forward. A **doubly linked list** is like a **two-way street** — each node knows its previous AND next neighbour.

```
null <-- [coat] <--> [orange juice] <--> [shoes] --> null
  head ^
```

Each node has THREE things: `previous`, `item`, `next`.

```java
public class DoublyLinkedListDemo {

    private class TwoWayNode {
        private String item;
        private TwoWayNode previous; // ← looks BACK
        private TwoWayNode next;     // → looks FORWARD

        public TwoWayNode(String newItem, TwoWayNode prev, TwoWayNode nxt) {
            item = newItem;
            previous = prev;
            next = nxt;
        }
    }

    private TwoWayNode head;

    public DoublyLinkedListDemo() { head = null; }

    public void addToStart(String itemName) {
        // New node: previous=null, next=old head
        TwoWayNode newHead = new TwoWayNode(itemName, null, head);
        if (head != null)
            head.previous = newHead; // old head now points BACK to new head
        head = newHead;
    }

    // Advantage of doubly linked: easy to delete a node —
    // just update both neighbors to skip over it
    public void outputForward() {
        TwoWayNode pos = head;
        while (pos != null) {
            System.out.print(pos.item + " ");
            pos = pos.next;
        }
        System.out.println();
    }

    public static void main(String[] args) {
        DoublyLinkedListDemo list = new DoublyLinkedListDemo();
        list.addToStart("shoes");
        list.addToStart("orange juice");
        list.addToStart("coat");
        list.outputForward(); // coat orange juice shoes
    }
}
```

---

## 🚶 TOPIC 5: Iterator Pattern

### The Analogy
An **iterator** is like a **bookmark** in a book. The list is the book. The iterator keeps track of "which page you're on" and lets you move forward one step at a time — `next()` turns the page.

The key methods:
- `restart()` — go back to page 1
- `hasNext()` — are there more pages?
- `next()` — turn to next page, return current item
- `peek()` — look at current page without turning it

```java
import java.util.NoSuchElementException;

public class LinkedListWithIterator {

    private class Node {
        private String item;
        private Node link;
        public Node(String newItem, Node linkValue) {
            item = newItem;
            link = linkValue;
        }
    }

    // ---- INNER ITERATOR CLASS ----
    public class ListIterator {
        private Node position;  // current bookmark position
        private Node previous;  // the node BEFORE position (for delete/insert)

        public ListIterator() {
            position = head;
            previous = null;
        }

        // Reset to start of list
        public void restart() {
            position = head;
            previous = null;
        }

        // Are there more nodes ahead?
        public boolean hasNext() {
            return (position != null);
        }

        // Return current item and ADVANCE forward
        public String next() {
            if (!hasNext())
                throw new NoSuchElementException();
            String toReturn = position.item;
            previous = position;
            position = position.link; // move forward
            return toReturn;
        }

        // Look at current item WITHOUT moving
        public String peek() {
            if (!hasNext())
                throw new IllegalStateException();
            return position.item;
        }

        // Delete the node at current position
        public void delete() {
            if (position == null) throw new IllegalStateException();
            if (previous == null) {
                // deleting head node
                head = head.link;
                position = head;
            } else {
                previous.link = position.link; // skip current node
                position = position.link;
            }
        }

        // Insert a new node BEFORE current position
        public void addHere(String newData) {
            if (position == null && previous != null) {
                // at end of list
                previous.link = new Node(newData, null);
            } else if (position == null || previous == null) {
                // at start (or empty list)
                LinkedListWithIterator.this.addToStart(newData);
            } else {
                // in the middle
                Node temp = new Node(newData, position);
                previous.link = temp;
                previous = temp;
            }
        }

        // Change the data at current position
        public void changeHere(String newData) {
            if (position == null) throw new IllegalStateException();
            position.item = newData;
        }
    }

    // ---- LinkedList methods ----
    private Node head;

    public LinkedListWithIterator() { head = null; }

    public ListIterator iterator() { return new ListIterator(); }

    public void addToStart(String itemName) {
        head = new Node(itemName, head);
    }

    // ---- Demo ----
    public static void main(String[] args) {
        LinkedListWithIterator list = new LinkedListWithIterator();
        ListIterator i = list.iterator();

        list.addToStart("shoes");
        list.addToStart("orange juice");
        list.addToStart("coat");
        // List: coat → orange juice → shoes

        // Print the list using iterator
        System.out.println("List contains:");
        i.restart();
        while (i.hasNext())
            System.out.println(i.next()); // coat, orange juice, shoes

        // Delete second item (orange juice)
        i.restart();
        i.next(); // skip "coat"
        System.out.println("Deleting: " + i.peek()); // orange juice
        i.delete();

        System.out.println("After delete:");
        i.restart();
        while (i.hasNext())
            System.out.println(i.next()); // coat, shoes

        // Insert "socks" before "shoes"
        i.restart();
        i.next(); // skip "coat"
        System.out.println("Adding 'socks' before: " + i.peek()); // shoes
        i.addHere("socks");

        System.out.println("After insert:");
        i.restart();
        while (i.hasNext())
            System.out.println(i.next()); // coat, socks, shoes
    }
}
```

---

## 🥞 TOPIC 6: Stack and Queue

### Stack — "Last In, First Out" (LIFO)

**Analogy**: A **stack of plates**. You always add and remove from the TOP. The last plate you placed is the first one you take off.

```
push("Billy")  → [Billy]
push("Lou")    → [Billy, Lou]  ← top
push("Polly")  → [Billy, Lou, Polly]  ← top

pop() → returns "Polly"
pop() → returns "Lou"
pop() → returns "Billy"
```

```java
public class Stack {
    private class Node {
        private String item;
        private Node link;
        public Node(String newItem, Node linkValue) {
            item = newItem; link = linkValue;
        }
    }
    private Node head; // "head" = top of stack

    public Stack() { head = null; }

    // push = add to top
    public void push(String itemName) {
        head = new Node(itemName, head);
    }

    // pop = remove from top AND return it
    public String pop() {
        if (head == null) throw new IllegalStateException("Stack is empty!");
        String returnItem = head.item;
        head = head.link;
        return returnItem;
    }

    public boolean isEmpty() { return (head == null); }

    public static void main(String[] args) {
        Stack stack = new Stack();
        stack.push("Billy Rubin");
        stack.push("Lou Pole");
        stack.push("Polly Ester");

        while (!stack.isEmpty())
            System.out.println(stack.pop());
        // Polly Ester (last in, first out!)
        // Lou Pole
        // Billy Rubin
    }
}
```

**Real use of Stack**: Reversing words! (from your Decode.java)
```java
// Push letters of a word onto a stack → pop them off → reversed!
// "olleh" pushed, then popped = "hello"
```

---

### Queue — "First In, First Out" (FIFO)

**Analogy**: A **line at a coffee shop**. First person in line gets served first. New people join at the back.

```
addToBack("Tom")     → [Tom]
addToBack("Dick")    → [Tom, Dick]
addToBack("Harriet") → [Tom, Dick, Harriet]

removeFront() → "Tom"   (served first!)
removeFront() → "Dick"
removeFront() → "Harriet"
```

```java
public class Queue {
    private class Node {
        private String item;
        private Node link;
        public Node(String newItem, Node linkValue) {
            item = newItem; link = linkValue;
        }
    }

    private Node front; // next to be served
    private Node back;  // end of the line

    public Queue() { front = null; back = null; }

    // Add new person to BACK of line
    public void addToBack(String itemName) {
        Node newEntry = new Node(itemName, null);
        if (front == null) {
            // empty queue — front and back are same
            back = newEntry;
            front = back;
        } else {
            back.link = newEntry; // current back points to new entry
            back = back.link;     // back moves to new entry
        }
    }

    // Who is next in line?
    public String whoIsNext() {
        if (front == null) return null;
        return front.item;
    }

    // Remove from front
    public boolean removeFront() {
        if (front != null) {
            front = front.link;
            return true;
        }
        return false;
    }

    public boolean isEmpty() { return (front == null); }

    public static void main(String[] args) {
        Queue q = new Queue();
        q.addToBack("Tom");
        q.addToBack("Dick");
        q.addToBack("Harriet");

        while (!q.isEmpty()) {
            System.out.println(q.whoIsNext());
            q.removeFront();
        }
        // Tom, Dick, Harriet (in order!)
    }
}
```

---

## 📚 TOPIC 7: Java Collections Framework

Java gives you ready-made data structures. Your `IteratorTest.java`, `Lists.java`, `Sets.java`, and `Maps.java` compare them.

### Lists: ArrayList vs LinkedList

```java
import java.util.*;

public class CollectionsDemo {
    public static void main(String[] args) {

        // ArrayList — backed by an array internally
        // Fast for: get(index) — random access
        // Slow for: insert/delete in MIDDLE (shifts everything)
        List<String> arrayList = new ArrayList<String>();
        arrayList.add("Carol");
        arrayList.add("Amy");
        arrayList.add("Bill");
        System.out.println(arrayList); // [Carol, Amy, Bill]

        // LinkedList — backed by a linked list internally
        // Fast for: insert/delete anywhere (just re-link nodes)
        // Slow for: get(index) — must walk from start
        List<String> linkedList = new LinkedList<String>();
        linkedList.add("Carol");
        linkedList.add("Amy");
        linkedList.add("Bill");
        System.out.println(linkedList); // [Carol, Amy, Bill]
    }
}
```

### Sets: TreeSet vs HashSet

A **Set** never stores duplicates! Add "Bill" twice → still stored only once.

```java
import java.util.*;

public class SetsDemo {
    public static void main(String[] args) {

        // TreeSet — keeps items SORTED (alphabetical for Strings)
        Set<String> treeSet = new TreeSet<String>();
        treeSet.add("Carol");
        treeSet.add("Amy");
        treeSet.add("Bill");
        treeSet.add("Bill"); // duplicate — ignored!
        System.out.println(treeSet); // [Amy, Bill, Carol] ← sorted!

        // HashSet — NO guaranteed order, but very fast
        Set<String> hashSet = new HashSet<String>();
        hashSet.add("Carol");
        hashSet.add("Amy");
        hashSet.add("Bill");
        hashSet.add("Bill"); // ignored!
        System.out.println(hashSet); // some random order

        // TreeSet in REVERSE order
        Set<String> reverseSet = new TreeSet<String>(Collections.reverseOrder());
        reverseSet.add("Carol");
        reverseSet.add("Amy");
        reverseSet.add("Bill");
        System.out.println(reverseSet); // [Carol, Bill, Amy]
    }
}
```

### Maps: HashMap vs TreeMap

A **Map** stores **key → value** pairs. Like a dictionary: word → definition.

```java
import java.util.*;

public class MapsDemo {
    public static void main(String[] args) {

        // HashMap — fast lookup, no order
        Map<String, Integer> hashMap = new HashMap<String, Integer>();
        hashMap.put("Alice", 90);
        hashMap.put("Bob", 85);
        hashMap.put("Carol", 92);

        System.out.println(hashMap.get("Bob")); // 85
        System.out.println(hashMap.get("Nobody")); // null

        // TreeMap — SORTED by key
        Map<String, Integer> treeMap = new TreeMap<String, Integer>();
        treeMap.put("Carol", 92);
        treeMap.put("Alice", 90);
        treeMap.put("Bob", 85);
        System.out.println(treeMap); // {Alice=90, Bob=85, Carol=92} ← sorted!

        // Iterate over keys of TreeMap in sorted order
        Set<String> keys = treeMap.keySet();
        for (String key : keys)
            System.out.println(key + " → " + treeMap.get(key));
    }
}
```

### Using an Iterator (from Java Collections)

```java
import java.util.*;

public class IteratorDemo {
    // Generic method: works on ANY Collection (ArrayList, LinkedList, TreeSet, etc.)
    public static <T> void printCollection(Collection<T> c) {
        Iterator<T> itr = c.iterator();
        while (itr.hasNext())
            System.out.print(itr.next() + " ");
        System.out.println();
    }

    public static void main(String[] args) {
        List<String> list = new ArrayList<String>();
        list.add("Carol"); list.add("Amy"); list.add("Bill");

        printCollection(list); // Carol Amy Bill

        Set<String> sorted = new TreeSet<String>();
        sorted.add("Carol"); sorted.add("Amy"); sorted.add("Bill");

        printCollection(sorted); // Amy Bill Carol (sorted!)
    }
}
```

### Performance Summary Table

| Operation | ArrayList | LinkedList |
|---|---|---|
| `get(index)` | ✅ Fast | ❌ Slow (walk from start) |
| Insert at middle | ❌ Slow (shift elements) | ✅ Fast (re-link) |
| Insert at start | ❌ Slow | ✅ Fast |
| Append at end | ✅ Fast | ✅ Fast |

| Operation | HashSet/HashMap | TreeSet/TreeMap |
|---|---|---|
| Search | ✅ Fastest | ✅ Fast |
| Sorted order | ❌ No | ✅ Yes |
| Insert | ✅ Fastest | ✅ Fast |

---

## 🧬 TOPIC 8: Cloneable (Shallow vs Deep Copy)

### The Analogy
Imagine you have a **document with a sticky note attached**.

- **Shallow copy**: You photocopy the document, but the sticky note on the copy is **the same actual sticky note** — if you change it, both copies are affected.
- **Deep copy**: You photocopy everything — the document AND make a **brand new sticky note**. Changes to one copy don't affect the other.

```java
// Interface to allow cloning (must be "publicly" clone-able)
public interface PubliclyCloneable extends Cloneable {
    public Object clone();
}
```

```java
// StockItem can clone itself
public class StockItem implements PubliclyCloneable {
    private String name;
    private int number;

    public StockItem(String nameData, int numberData) {
        name = nameData; number = numberData;
    }

    public void setName(String newName) { name = newName; }

    public String toString() { return name + " " + number; }

    // Deep clone — creates a truly new StockItem
    public Object clone() {
        try {
            return super.clone(); // OK here because String and int are simple
        } catch (CloneNotSupportedException e) {
            return null;
        }
    }

    public boolean equals(Object other) {
        if (other == null) return false;
        if (getClass() != other.getClass()) return false;
        StockItem o = (StockItem) other;
        return name.equalsIgnoreCase(o.name) && number == o.number;
    }
}
```

```java
// Demonstrating deep copy (from your DeepDemo.java concept)
public class CloneDemo {
    public static void main(String[] args) {
        // Imagine a list with two StockItems
        // originalList: [red dress, black shoe]

        // SHALLOW copy: both lists share the SAME StockItem objects
        // If you change name in copy → original ALSO changes (bad!)

        // DEEP copy: each node's data is cloned separately
        // If you change name in copy → original is NOT affected (good!)

        // The deep copy in LinkedList uses: (T)(position.data).clone()
        // This creates a brand new StockItem for each node

        StockItem original = new StockItem("red dress", 1);
        StockItem shallowCopy = original;           // same object!
        StockItem deepCopy = (StockItem) original.clone(); // new object!

        shallowCopy.setName("orange pants");
        System.out.println(original.toString()); // "orange pants 1" ← CHANGED! (shallow)

        deepCopy.setName("blue jeans");
        System.out.println(original.toString()); // still "orange pants 1" ← unchanged (deep)
    }
}
```

---

## 🔵 TOPIC 9: Set Operations (Union & Intersection)

### The Analogy
- **Union**: Combine two groups, remove duplicates. "All students in Class A OR Class B."
- **Intersection**: Only items in BOTH groups. "Students in both the math club AND chess club."

```java
// Set class using a linked list internally (from your Set.java)
public class SetOperationsDemo {

    // Using Java's built-in HashSet for demonstration
    public static void main(String[] args) {
        java.util.Set<String> round = new java.util.HashSet<>();
        round.add("peas"); round.add("ball"); round.add("pie"); round.add("grapes");

        java.util.Set<String> green = new java.util.HashSet<>();
        green.add("peas"); green.add("grapes"); green.add("hose"); green.add("grass");

        // UNION — everything in either set
        java.util.Set<String> union = new java.util.HashSet<>(round);
        union.addAll(green); // adds all of green, skips duplicates
        System.out.println("Union: " + union);
        // peas, ball, pie, grapes, hose, grass (no duplicates)

        // INTERSECTION — only items in BOTH sets
        java.util.Set<String> intersection = new java.util.HashSet<>(round);
        intersection.retainAll(green); // keep only what's in green too
        System.out.println("Intersection: " + intersection);
        // peas, grapes (in both sets)

        // Contains check
        System.out.println("ball in round? " + round.contains("ball")); // true
        System.out.println("ball in green? " + green.contains("ball")); // false
    }
}
```

---

## 🌳 TOPIC 10: Disjoint Sets

### The Analogy
Imagine students sorted into **different clubs**. Each student knows which club they belong to (by pointing to the club's representative/head). Two students are in the **same club** if they point to the same head.

**Union**: Merge two clubs into one — all members of club B now point to club A's head.

```java
// Simplified concept from your DisjointSet.java
public class DisjointSetConcept {
    public static void main(String[] args) {
        // Each node knows its "head" (representative of its set)
        // Two nodes are in the SAME set if head == head

        // set1 contains: tiger, lynx, cheetah
        // set2 contains: wolf, fox

        // tiger.getSet() == cheetah.getSet() → TRUE (same set)
        // lynx.getSet()  == fox.getSet()      → FALSE (different sets)
        // wolf.getSet()  == fox.getSet()       → TRUE (same set)

        // After union(set1, set2):
        // ALL nodes from set2 have their head changed to set1's head
        // Now lynx.getSet() == fox.getSet() → TRUE (merged!)

        System.out.println("Key point: union() makes every node in set2");
        System.out.println("point to set1's head node.");
        System.out.println("After union, isMemberOf() checks the combined list.");
    }
}
```

---

## 📊 Quick Cheat Sheet for Finals

| Concept | Key Idea | Main Methods |
|---|---|---|
| **ArrayList** | Resizable array | add, get, set, remove, size, indexOf |
| **Generic class `<T>`** | One class, any type | Declare T, use T in fields/methods |
| **Generic method `<E>`** | One method, any type | Put `<E>` before return type |
| **Overloading** | Multiple methods, same name | Different parameter types |
| **Linked List** | Chain of nodes | addToStart, deleteHeadNode, size, contains |
| **Doubly Linked** | Each node knows prev+next | Easier delete, can go backwards |
| **Iterator** | Bookmark through list | restart, hasNext, next, peek, delete, addHere |
| **Stack (LIFO)** | Plates pile | push, pop, isEmpty |
| **Queue (FIFO)** | Line at store | addToBack, removeFront, whoIsNext |
| **TreeSet/TreeMap** | Sorted, no duplicates | add, contains, iterator (sorted) |
| **HashSet/HashMap** | Fast, unordered | add/put, contains/get |
| **Shallow copy** | Same objects shared | `=` or simple copy |
| **Deep copy** | New independent objects | `clone()` on each element |
| **Union** | All items from both sets | combine, remove duplicates |
| **Intersection** | Only items in both | keep only shared items |
| **Disjoint Set** | Groups with one head | add, union, isMemberOf, getSet |

---

Good luck on your finals! 🍀 If any topic feels unclear, just ask and I'll go even deeper on it.

# Theory Deep Dive: LinkedList, ArrayList & Collections/Iterators

---

## PART 1: ARRAYLIST

### What is an ArrayList?

Think of a regular **array** like a **row of fixed lockers** in a school. When you buy lockers, you decide upfront: "I need exactly 10 lockers." You can't add an 11th locker later — the row is fixed forever.

An **ArrayList** is like a **magical row of lockers that can grow**. If you fill all 10 and need an 11th, the ArrayList quietly builds a bigger row behind the scenes, moves everything over, and gives you more space. You never have to worry about running out of room.

---

### Why ArrayList over a regular Array?

| Regular Array | ArrayList |
|---|---|
| Fixed size — decided at creation | Grows automatically as needed |
| You must know size in advance | You don't need to know size upfront |
| Cannot easily insert in the middle | Has built-in methods for insert, remove |
| `array[i]` syntax | `list.get(i)` method |

---

### How ArrayList stores data internally

Internally, ArrayList **does** use an array — it's just hidden from you. When you create `new ArrayList<String>(20)`, that `20` is a **hint** about how many items you expect. It's called the **initial capacity**. But if you add a 21st item, the ArrayList silently creates a bigger internal array and copies everything over. You never see this happen.

---

### Indexing — Zero-Based

ArrayList (like arrays) uses **zero-based indexing**. This means:
- The **first item** is at index **0**
- The **second item** is at index **1**
- The **last item** is at index **size - 1**

Think of it like apartment floors in some countries — the ground floor is "Floor 0."

---

### How `add(index, item)` works — Shifting

When you insert an item in the **middle** of an ArrayList, Java has to **shift** every item after that position one spot to the right to make room. 

Imagine you're in a row of chairs and someone wants to sit in the middle — everyone to the right has to slide over one seat.

This is why inserting in the **middle** of an ArrayList is **slow** for large lists — the more items after the insertion point, the more shifting has to happen.

---

### How `remove(index)` works — Shifting again

The opposite happens on removal. When you remove an item from the middle, every item after it **shifts left** to close the gap.

---

### `size()` vs Capacity

- **Capacity** = how many slots are available internally (like how many lockers exist)
- **Size** = how many items are actually stored (like how many lockers are actually in use)

`size()` gives you the actual count of items, not the capacity.

---

### The For-Each Loop

The **for-each loop** (also called the **enhanced for loop**) is a clean way to visit every item in an ArrayList one by one, from start to finish, without needing an index counter. It's like a conveyor belt — items come to you one at a time, in order, until the belt is empty.

---

## PART 2: LINKED LIST

### What is a Linked List?

Forget lockers. Now think of a **treasure hunt**. Each clue is hidden at a different location across the city. When you find clue #1, it gives you:
1. Some treasure (the data)
2. The address of the next clue (the link)

You can't jump directly to clue #5 — you must follow the chain from #1 → #2 → #3 → #4 → #5.

Each "clue envelope" in a linked list is called a **Node**.

---

### The Node — The Building Block

Every node contains exactly **two things**:
1. **Data** — the actual value stored (a name, a number, an object)
2. **Link (or next/pointer)** — a reference pointing to the next node in the chain

The very last node has its link set to **null** — a dead end, meaning "nothing comes after me."

```
[ "Apples" | link→ ] ——→ [ "Bananas" | link→ ] ——→ [ "Cantaloupe" | null ]
     ↑
   head
```

---

### The Head

The linked list itself only holds **one variable**: `head`. This is a reference to the **first node**. Everything else is reachable by following the chain of links.

If `head` is `null`, the list is empty.

---

### How `addToStart` works

Adding to the start of a linked list is elegant and fast:
1. Create a new node
2. Make its link point to the current head (old first node)
3. Make head point to the new node

The new node is now the first node, and it already points to the old first node. No shifting needed — unlike ArrayList!

**Analogy**: Imagine a line of people holding hands. To add someone to the front, the new person grabs the hand of the current front person, and you designate the new person as the front. Done in an instant, no matter how long the line is.

---

### How `deleteHeadNode` works

Just move `head` forward to the second node. The old first node is now disconnected and Java's garbage collector will clean it up automatically.

**Analogy**: The front person in the hand-holding line lets go and walks away. The second person is now the new front.

---

### Why Linked List vs ArrayList?

| Situation | Winner | Why |
|---|---|---|
| Random access (`get(5)`) | ArrayList | Direct jump by index |
| Insert at start | LinkedList | Just re-link, no shifting |
| Insert in middle | LinkedList | Just re-link |
| Insert at end | ArrayList | Direct, no traversal needed |
| Memory overhead | ArrayList | LinkedList needs extra memory for each link reference |

**The core tradeoff**: ArrayList is like a row of numbered seats — you can jump to seat 47 instantly. LinkedList is like a chain — to get to link 47, you must follow 46 previous links one by one.

---

### The Inner Node Class

In your course files, the `Node` class is defined **inside** the linked list class as a **private inner class**. This is deliberate:

- It keeps `Node` hidden from the outside world — no other class needs to know about it
- Node objects are an **implementation detail** — the user of the list shouldn't care how data is stored internally, only what operations they can do

This is called **encapsulation** — hiding internal machinery and only exposing a clean interface.

---

### LinkedList vs Array — Size at Creation

- With a regular array: you must declare `new String[10]` — size locked in
- With a linked list: starts with just `head = null` and grows by adding nodes one at a time, as needed

A linked list never wastes space reserving slots — it only uses exactly as much memory as there are nodes.

---

### Generic Linked List — `LinkedList3<T>`

A **generic linked list** uses `<T>` as a placeholder type. This means you write the linked list logic **once** and it works for:
- A list of Strings
- A list of Integers
- A list of custom objects like `Entry` or `StockItem`

Without generics, you'd need to write a separate `StringLinkedList`, `IntegerLinkedList`, etc. — same logic repeated over and over.

**Analogy**: A generic container is like a **cardboard box**. The box itself doesn't care if you put books, shoes, or dishes inside — it just holds things. The `<T>` is like saying "this box holds whatever type you tell me."

---

### The `equals()` Method in LinkedList

Two linked lists are considered equal if:
1. They have the **same number of nodes**
2. Every node at the same position holds **equal data**

The method walks both lists simultaneously, comparing node by node. If any pair mismatches, it returns false immediately.

---

## PART 3: DOUBLY LINKED LIST

### What is a Doubly Linked List?

A regular linked list is a **one-way street** — you can only travel forward. A **doubly linked list** is a **two-way street** — each node knows both its next neighbour AND its previous neighbour.

Each node now has **three things**:
1. **Data** — the value
2. **Next** — reference to the node ahead
3. **Previous** — reference to the node behind

```
null ←— [coat] ←——→ [orange juice] ←——→ [shoes] —→ null
```

---

### Why Doubly Linked?

The main advantage: **deletion and insertion become easier** at any position.

In a regular (singly) linked list, to delete a node, you need to know the node **before** it (so you can re-link around it). This is why the iterator keeps track of `previous`. But in a doubly linked list, every node **already knows** its previous neighbour — no need to track it separately.

---

### Trade-off

Doubly linked lists use **more memory** per node (two references instead of one). There's always a space-vs-convenience trade-off.

---

## PART 4: ITERATOR PATTERN

### What is an Iterator?

An **iterator** is an object that acts as a **moveable bookmark** inside a collection. It lets you walk through the collection step by step, without exposing the internal structure (nodes, links, etc.) of the collection.

**Analogy**: Imagine a museum with rooms connected by doors. The museum is the collection. An **audio guide device** is the iterator — it tells you what's in the current room, and when you press "next," it moves you to the next room. You don't need to know the layout of the museum — the guide handles navigation for you.

---

### Why Use an Iterator Instead of Direct Access?

With an ArrayList, you can use an index (`get(0)`, `get(1)`...) to access items. But with a linked list, you can't jump to index 5 directly — you have to follow the chain.

The iterator **hides** this complexity. The user just calls `hasNext()` and `next()` without worrying about nodes and links.

Additionally, the same iterator interface works for **any collection** — ArrayList, LinkedList, TreeSet, HashSet — allowing you to write generic code that works with any of them.

---

### The Four Core Iterator Operations

**`restart()`** — Moves the bookmark back to the very beginning of the list. Like rewinding a video to the start.

**`hasNext()`** — Asks "is there anything ahead of my bookmark?" Returns true if there's at least one more item, false if you've reached the end.

**`next()`** — Returns the item at the current position AND advances the bookmark one step forward. It's like reading a word and then moving your finger to the next word.

**`peek()`** — Returns the item at the current position WITHOUT moving the bookmark. You look at the word without moving your finger.

---

### The `previous` Pointer in the Iterator

The iterator keeps track of **two positions**:
- `position` — where the iterator currently is
- `previous` — the node just behind `position`

This is needed for two operations:

**`delete()`** — To delete the current node, you need to connect the node **before** it directly to the node **after** it (skipping over the deleted one). That's why `previous` is tracked.

**`addHere()`** — To insert a new node before the current position, you need to know the node behind, so you can wire the new node between `previous` and `position`.

---

### Inner Iterator Class

The iterator is defined as an **inner class** inside the linked list class. This is important because:

- The iterator needs access to `head` (a private variable of the linked list)
- As an inner class, it has automatic access to all private members of the outer class
- This keeps the iterator tightly coupled to the specific list it belongs to

---

### The `changeHere()` Operation

This lets you **modify the data** in the node at the current position without deleting and re-inserting it. The iterator directly changes the data inside the node it's pointing at.

---

### Warning: Iterator + List Modification

If you modify the linked list directly (e.g., call `addToStart()`) while an iterator is active on it, the iterator's internal `position` and `previous` may no longer make sense. Always call `restart()` on the iterator after directly modifying the list.

---

## PART 5: JAVA COLLECTIONS FRAMEWORK

### What is the Collections Framework?

Java provides a set of **ready-made, well-tested data structure classes** so you don't have to build everything from scratch. These include lists, sets, maps, and utilities to sort and search them.

Think of it as Java handing you a **pre-built toolbox** of data structures. Each tool is optimized and tested — you just choose the right one for the job.

---

### The Hierarchy — Interfaces and Implementations

The Collections Framework is built on **interfaces** (contracts that say "this collection must support these operations") and **implementations** (the actual classes that fulfill those contracts).

```
Collection
├── List (ordered, allows duplicates)
│   ├── ArrayList
│   └── LinkedList
└── Set (no duplicates)
    ├── TreeSet (sorted)
    └── HashSet (unordered, fast)

Map (key → value pairs)
├── HashMap (unordered, fast)
└── TreeMap (sorted by key)
```

---

### List Interface

A **List** is an **ordered collection that allows duplicates**. "Ordered" means items stay in the order you inserted them (not alphabetical — insertion order). You can have "Bill" twice in a list.

Both `ArrayList` and `LinkedList` implement the `List` interface, so they share the same method names (`add`, `remove`, `get`, `size`, etc.). The difference is only in **internal structure and performance**.

---

### Set Interface

A **Set** is a collection that **does not allow duplicates**. If you try to add the same item twice, the second addition is silently ignored.

**Analogy**: A set is like a **guest list for a party** where each person can only appear once. Write "Bill" twice — the second time, the bouncer says "Bill's already on the list" and ignores it.

---

### TreeSet vs HashSet

**TreeSet**:
- Stores items in **sorted order** (alphabetical for Strings, numerical for numbers)
- Uses a **binary search tree** internally
- Slightly slower than HashSet due to sorting overhead
- Use when you need items in a predictable, sorted order

**HashSet**:
- Stores items in **no particular order**
- Uses a **hash table** internally — extremely fast for adding and searching
- Use when you just need to check "is this item in the set?" quickly and don't care about order

**Analogy**:
- HashSet = a messy pile of sticky notes. Finding one is fast if you know the system, but there's no visible order.
- TreeSet = sticky notes arranged alphabetically on a wall. Easy to scan in order, but requires extra effort to maintain the arrangement.

---

### Map Interface

A **Map** stores **key-value pairs** — like a real-world dictionary where every word (key) maps to its definition (value). Every key must be unique. Values can repeat.

**Analogy**: A phone book. Each name (key) maps to a phone number (value). You look up by name to get the number.

Operations:
- `put(key, value)` — add or update an entry
- `get(key)` — look up the value for a key (returns null if key doesn't exist)
- `keySet()` — get all the keys as a Set

---

### TreeMap vs HashMap

**TreeMap**: Keys are kept in **sorted order**. Traversing the keys gives you alphabetical/numerical order. Useful when you need to process keys in order.

**HashMap**: Keys are in **no particular order**. Very fast for `put` and `get` operations. Use when order doesn't matter.

---

### The Iterator from Java Collections

Java's built-in `Iterator<T>` interface works with **any** collection. You get an iterator by calling `.iterator()` on any collection.

It has three core methods:
- `hasNext()` — is there another item?
- `next()` — get the next item and advance
- `remove()` — remove the last item returned (optional, not always used)

The power of using `Iterator<T>` generically is that the **same code** can walk through an ArrayList, a LinkedList, a TreeSet, or a HashSet — you write it once, it works everywhere. This is **polymorphism** in action.

---

### Sorting Collections

**`Collections.sort(list)`** — Sorts any `List` (ArrayList or LinkedList) in natural order (alphabetical, numerical). Works because it's a **utility method** in the `java.util.Collections` class.

**`Arrays.sort(array)`** — Sorts a regular array.

For a **TreeSet** or **TreeMap**, you don't need to sort — they maintain sorted order **automatically** at all times. Every insertion keeps them sorted.

To reverse the natural sort order, you can pass `Collections.reverseOrder()` to the TreeSet constructor.

---

### `Collections.reverseOrder()`

This gives you a **comparator** that tells the TreeSet to sort in **descending** order instead of ascending. A comparator is essentially a rule for how to compare two items.

---

## PART 6: KEY THEORETICAL CONCEPTS TO REMEMBER

### Encapsulation

All these data structures use encapsulation — the internal implementation (nodes, links, arrays) is hidden. Users interact only through public methods. This means the implementation can change without affecting code that uses the class.

---

### Inner Classes

Nodes are defined as inner classes inside their respective list classes. This is because:
- Node is an **implementation detail** — the outside world shouldn't see it
- The inner class can access the outer class's private members directly
- It keeps related code together

---

### Null References

`null` is used throughout linked lists as a **sentinel value** — it signals "nothing here" or "end of the list." The last node's link is null. An empty list has `head = null`. Attempting to access data through a null reference causes a **NullPointerException** — a very common bug.

---

### Reference vs Value

In Java, when you do `position = position.link`, you are not copying data — you are making `position` point to whatever `position.link` was pointing to. These are **references**, not copies of objects. This is fundamental to how linked lists work.

---

### Time Complexity — The Big Picture

| Operation | ArrayList | LinkedList |
|---|---|---|
| Access by index | Instant | Must walk from start |
| Insert/delete at start | Slow (shift all) | Instant (re-link) |
| Insert/delete at end | Instant | Instant (if tail tracked) |
| Insert/delete in middle | Slow (shift half) | Fast (re-link) but finding the spot requires walking |
| Search | Walk the whole list | Walk the whole list |

---

### Why Inner Iterator Class Has Access to `head`

This is a critical Java concept. When `ListIterator` is an inner class of `LinkedList`, it can directly access `head` even though `head` is `private` in the outer class. Java grants inner classes full access to all members (private included) of their enclosing class. This is why iterators work — they can read and modify the list's private structure directly.

---

That covers all the theory! The core insight tying everything together is this: **every data structure is a trade-off**. ArrayList wins on random access, LinkedList wins on insertion/deletion, Sets eliminate duplicates, Maps associate keys with values, and iterators give you a uniform way to walk through any of them. Choose the right tool for the job. 🎯