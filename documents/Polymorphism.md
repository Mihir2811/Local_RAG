# Chapter 8 — Polymorphism & Abstract Classes 🎭

Great timing — this chapter builds **directly** on Chapter 7. Let's go step by step.

---

## 🌍 The Big Picture First

There are **3 pillars of OOP**. You've already learned two:

| Pillar | Meaning |
|---|---|
| 1. **Encapsulation** | Hide data, expose only what's needed |
| 2. **Inheritance** | Child class reuses parent's code |
| 3. **Polymorphism** | One variable can behave as many types |

Today is all about **Polymorphism** — literally *"many shapes"*.

---

## 🎭 PART 1 — What IS Polymorphism?

### The Analogy

Imagine a **TV remote control**. It has one button called `POWER`. When you point it at a TV, it turns on a TV. Point it at an air conditioner — it turns on the AC. Same button, same action name (`POWER`), but **different behaviour** depending on what device it's pointed at.

That is polymorphism. **One method name, many different behaviours** depending on the actual object.

---

### The Core Idea in Code

```java
// Imagine: Animal is the parent, Pig/Cow/Dog are children

Animal myAnimal;           // ONE variable of parent type

myAnimal = new Pig();
myAnimal.talk();           // says "Oink!"

myAnimal = new Cow();
myAnimal.talk();           // says "Moo!"

myAnimal = new Dog();
myAnimal.talk();           // says "Woof!"
```

The **same variable** `myAnimal` points to different objects, and calls the **right version** of `talk()` each time — automatically. That's polymorphism.

---

## ⬆️ PART 2 — Upcasting & Downcasting

### The Analogy

Think of types as **boxes of different sizes**. A child class is a *smaller, more specific* box that fits inside the parent's *larger, more general* box.

- **Upcasting** = putting the small box **into** the big box → Always safe ✅
- **Downcasting** = taking the small box **out of** the big box → Risky, need to be careful ⚠️

---

### Upcasting — Always Allowed

```java
// Parent type variable ← Child object
Animal a = new Pig();    // ✅ UPCASTING — safe, always works
```

This works because "a Pig IS-A Animal" is always true.

---

### Downcasting — Needs Explicit Cast

```java
Animal a = new Pig();    // upcast first
Pig p = (Pig) a;         // ✅ downcast — works because 'a' actually holds a Pig

Animal a2 = new Animal();
Pig p2 = (Pig) a2;       // ❌ RUNTIME ERROR! a2 holds a plain Animal, not a Pig
```

---

### 📝 Full Runnable Example — Upcasting & Downcasting

```java
// UpDownDemo.java
// Shows upcasting and downcasting clearly

class Creature {
    private String name;

    public Creature(String name) {
        this.name = name;
    }

    public String getName() { return name; }

    public void breathe() {
        System.out.println(name + " breathes air.");
    }
}

class Platypus extends Creature {

    public Platypus(String name) {
        super(name);
    }

    // A method ONLY Platypus has
    public void layEgg() {
        System.out.println(getName() + " lays an egg! (weird for a mammal...)");
    }
}

public class UpDownDemo {

    public static void main(String[] args) {

        // ---- UPCASTING ----
        // A Platypus IS-A Creature, so this is always safe
        Creature c = new Platypus("Perry");   // upcast ✅
        c.breathe();                          // works — inherited method
        // c.layEgg();                        // ❌ COMPILE ERROR!
                                              // Creature type doesn't know about layEgg()

        System.out.println();

        // ---- DOWNCASTING ----
        // We know 'c' actually holds a Platypus, so we can cast it back
        Platypus p = (Platypus) c;            // downcast ✅ safe here
        p.breathe();
        p.layEgg();                           // Now we can use the child method!

        System.out.println();

        // ---- DANGEROUS DOWNCAST ----
        Creature c2 = new Creature("Generic");
        // Platypus p2 = (Platypus) c2;      // ❌ RUNTIME ERROR: ClassCastException
                                              // c2 is just a plain Creature, not a Platypus

        // ---- SAFE CHECK with instanceof ----
        if (c instanceof Platypus) {
            Platypus p3 = (Platypus) c;
            p3.layEgg();
        }
    }
}
```

**Output:**
```
Perry breathes air.

Perry breathes air.
Perry lays an egg! (weird for a mammal...)

Perry lays an egg! (weird for a mammal...)
```

---

### The Casting Rules — Summary Table

| Situation | Compile? | Runtime? |
|---|:---:|:---:|
| `Parent p = new Child()` — upcast, no cast needed | ✅ | ✅ |
| `Child c = new Parent()` — no cast, wrong direction | ❌ | — |
| `Child c = (Child) parentVar` — downcast, parentVar actually holds a Child | ✅ | ✅ |
| `Child c = (Child) parentVar` — parentVar holds a plain Parent | ✅ | ❌ ClassCastException |
| `Unrelated x = (Unrelated) parentVar` — different branch entirely | ❌ | — |

> 💡 **Tip:** Before a downcast, always use `instanceof` to check:
> ```java
> if (myAnimal instanceof Pig) {
>     Pig p = (Pig) myAnimal;
> }
> ```

---

## 🔗 PART 3 — Static vs Dynamic Binding

### The Analogy

Imagine you're directing a play. You have two options:

- **Static (early) binding** = Before the play starts, you write in the script: "Scene 3: Actor Bob will speak." No flexibility — it's decided at writing time.
- **Dynamic (late) binding** = The script just says: "Scene 3: the DETECTIVE speaks." Which actor plays the detective is only decided on the night of the show — at runtime.

Java uses **dynamic binding by default** for regular methods. This is what makes polymorphism work!

---

### Static Binding (Compile-Time)
The compiler knows exactly which method to call before the program runs.

Used for: `private`, `final`, and `static` methods.

### Dynamic Binding (Run-Time)
Java waits until the program is actually running to decide which version of the method to call — based on the **actual type** of the object.

Used for: all regular (instance) methods.

---

### ⚠️ Special Case: `static` Methods — NO Dynamic Binding!

```java
class Parent {
    public static void classMethod() {
        System.out.println("ClassMethod in Parent");
    }
    public void instanceMethod() {
        System.out.println("InstanceMethod in Parent");
    }
}

class Child extends Parent {
    public static void classMethod() {      // this is "hiding", NOT overriding
        System.out.println("ClassMethod in Child");
    }
    public void instanceMethod() {          // this IS overriding
        System.out.println("InstanceMethod in Child");
    }
}

public class BindingDemo {
    public static void main(String[] args) {

        Parent p = new Child();             // upcast

        p.instanceMethod();  // → "InstanceMethod in Child"  (dynamic — looks at actual type)
        p.classMethod();     // → "ClassMethod in Parent"    (static  — looks at declared type)
    }
}
```

**Output:**
```
InstanceMethod in Child
ClassMethod in Parent
```

> 🧠 **Why?** For `instanceMethod()`, Java looks at what `p` **actually is** (a Child) at runtime → uses Child's version.
> For `classMethod()`, Java looks at what `p` was **declared as** (Parent) at compile time → uses Parent's version. Static methods are bound to the class, not the object.

---

## 🐄 PART 4 — Polymorphism in Action (The Farm Example)

This is where polymorphism becomes really powerful. Imagine you have a farm database, and you don't know at write-time which animals will be in it.

```java
// FarmPoly.java
// Polymorphism makes this loop work for ANY animal type

abstract class Animal {
    private String name;
    private int weight;

    public Animal(String name, int weight) {
        this.name = name;
        this.weight = weight;
    }

    public String getName()   { return name;   }
    public int    getWeight() { return weight; }

    // Every animal talks — but HOW is decided by the subclass
    public abstract String talk();

    // toString uses talk() — polymorphism makes the RIGHT talk() get called!
    public String toString() {
        return "Hi, I'm " + name + " and I say: " + talk();
    }
}

class Pig extends Animal {
    public Pig(String name, int weight) { super(name, weight); }
    public String talk() { return "Oink, Oink!"; }
}

class Cow extends Animal {
    public Cow(String name, int weight) { super(name, weight); }
    public String talk() { return "Moo, Moo!"; }
}

class Chicken extends Animal {
    public Chicken(String name, int weight) { super(name, weight); }
    public String talk() { return "Cluck, Cluck!"; }
}

public class FarmPoly {

    public static void main(String[] args) {

        // ONE array of parent type holds ANY mix of animals
        Animal[] farm = new Animal[4];
        farm[0] = new Pig("Porky", 120);
        farm[1] = new Cow("Elmer", 1200);
        farm[2] = new Chicken("Beak", 5);
        farm[3] = new Pig("Wilbur", 90);

        // ONE loop handles ALL animal types automatically!
        System.out.println("--- Morning Roll Call ---");
        for (int i = 0; i < farm.length; i++) {
            System.out.println(farm[i]);    // calls each animal's own toString()
        }
    }
}
```

**Output:**
```
--- Morning Roll Call ---
Hi, I'm Porky and I say: Oink, Oink!
Hi, I'm Elmer and I say: Moo, Moo!
Hi, I'm Beak and I say: Cluck, Cluck!
Hi, I'm Wilbur and I say: Oink, Oink!
```

> 🔑 Without polymorphism, you'd need a separate `if/else` for each animal type in the loop. With polymorphism, **one line handles everything** — and if you add a `Sheep` class later, the loop still works with zero changes.

---

## 🏛️ PART 5 — Abstract Classes

### The Analogy

Think of an **abstract class as a blueprint that's too vague to build from directly**. An architect might draw a general "Building" blueprint with a placeholder that says "must have a roof" — but doesn't say what type of roof. Every specific building (House, Mosque, Hospital) must fill in that detail.

You can't build from the general blueprint alone — it's too vague. But all specific buildings **must** follow it.

---

### The Rules

```java
// Abstract class — too vague to instantiate directly
abstract class Shape {

    // Abstract method — child MUST provide the body
    public abstract double area();

    // Concrete method — works for all shapes
    public void display() {
        System.out.println("This shape has area: " + area());
    }
}

class Square extends Shape {
    private double side;
    public Square(double side) { this.side = side; }
    public double area() { return side * side; }    // MUST implement this
}

class Circle extends Shape {
    private double radius;
    public Circle(double radius) { this.radius = radius; }
    public double area() { return Math.PI * radius * radius; } // MUST implement this
}

// Shape s = new Shape();   // ❌ COMPILE ERROR — can't instantiate abstract class!
```

---

### 📝 Full Runnable Example — Abstract Classes + Polymorphism Together

```java
// AbstractDemo.java
// Abstract class + polymorphism = very elegant design

abstract class Vehicle {
    private String brand;
    private int year;

    public Vehicle(String brand, int year) {
        this.brand = brand;
        this.year  = year;
    }

    public String getBrand() { return brand; }
    public int    getYear()  { return year;  }

    // Every vehicle moves — but HOW is specific to each type
    public abstract String move();

    // Every vehicle makes a sound — specific to each type
    public abstract String sound();

    // This method works for ALL vehicles because it uses the abstract methods
    // Polymorphism + abstract methods = power!
    public String toString() {
        return year + " " + brand + " | moves: " + move()
               + " | sounds like: " + sound();
    }
}

class Car extends Vehicle {
    public Car(String brand, int year) { super(brand, year); }
    public String move()  { return "drives on roads"; }
    public String sound() { return "Vroom!"; }
}

class Boat extends Vehicle {
    public Boat(String brand, int year) { super(brand, year); }
    public String move()  { return "sails on water"; }
    public String sound() { return "Chug Chug!"; }
}

class Plane extends Vehicle {
    public Plane(String brand, int year) { super(brand, year); }
    public String move()  { return "flies in the air"; }
    public String sound() { return "Whoooosh!"; }
}

public class AbstractDemo {

    public static void main(String[] args) {

        // Polymorphic array of Vehicle — the parent type
        Vehicle[] garage = {
            new Car("Toyota", 2022),
            new Boat("Yamaha", 2019),
            new Plane("Boeing", 2020),
            new Car("Honda", 2023)
        };

        System.out.println("=== Vehicle Report ===");
        for (Vehicle v : garage) {
            System.out.println(v);           // calls the right move() and sound() each time
        }

        // Vehicle v = new Vehicle("X", 2020);  // ❌ ERROR — abstract class!
    }
}
```

**Output:**
```
=== Vehicle Report ===
2022 Toyota | moves: drives on roads | sounds like: Vroom!
2019 Yamaha | moves: sails on water | sounds like: Chug Chug!
2020 Boeing | moves: flies in the air | sounds like: Whoooosh!
2023 Honda | moves: drives on roads | sounds like: Vroom!
```

---

## 📋 Abstract Class Rules Summary

| Rule | Example |
|---|---|
| Cannot be instantiated | `new Shape()` → ❌ |
| Can have abstract methods | `abstract double area();` |
| Can have concrete methods too | `public void display() {...}` |
| Can have constructors | Used by child via `super()` |
| Cannot be `final` | `final abstract` → ❌ contradiction |
| Abstract methods can't be `private` or `final` | Children must be able to override them |
| Child must implement ALL abstract methods… | …or itself be declared `abstract` |

---

## 🔑 PART 6 — Why Not Just Use Constructors to Copy? (The `clone()` Intro)

When you copy objects using a **copy constructor**, you call it by name (e.g., `new Animal(other)`). But this name is fixed — it's always `Animal`.

When you use **`clone()`**, every class inherits this **same method name** from `Object`. That means polymorphism works with it!

```java
// With copy constructor — polymorphism DOESN'T help
Animal[] copy = new Animal[original.length];
for (int i = 0; i < original.length; i++) {
    copy[i] = new Animal(original[i]);  // always makes an Animal,
}                                       // even if original[i] is actually a Pig!

// With clone() — polymorphism DOES help
Animal[] copy = new Animal[original.length];
for (int i = 0; i < original.length; i++) {
    copy[i] = original[i].clone();      // makes the RIGHT type: Pig, Cow, etc.
}
```

> The key insight: `clone()` is the same name in all classes → polymorphism can dispatch to the right version automatically.

---

## 📊 CHAPTER SUMMARY

| Concept | One-Line Summary |
|---|---|
| **Polymorphism** | One variable, many types — the right method called at runtime |
| **Upcasting** | Child object assigned to parent variable → always safe |
| **Downcasting** | Parent variable cast back to child → needs `(ChildType)` cast, can fail |
| **`instanceof`** | Safely check the actual type before downcasting |
| **Dynamic binding** | Java decides which method to call at **runtime** — default for instance methods |
| **Static binding** | Method decided at **compile time** — for `private`, `final`, `static` methods |
| **Abstract class** | Blueprint class — too vague to instantiate, must be extended |
| **Abstract method** | Has no body — child MUST provide the body |
| **`clone()`** | Same name in all classes → polymorphism works with it unlike copy constructors |

---

## ✅ Quick Self-Check Questions

1. What does "polymorphism" literally mean, and what does it do in Java?
2. Can you assign a `Dog` object to an `Animal` variable? What is this called?
3. What is the difference between a compile error and a runtime error in casting?
4. Why can't you override `static` methods using polymorphism?
5. Can you create an object from an abstract class? Why or why not?
6. What happens if a child class doesn't implement all abstract methods?
7. What does `instanceof` do?

---

Whenever you want, share your answers or ask me to dig deeper into any part — especially casting, which tends to come up a lot in programming exams! 🚀