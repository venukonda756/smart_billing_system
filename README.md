#  Smart Grocery Billing System

##  Introduction

This project is a simple Python-based grocery billing system.
It simulates how a supermarket billing system works in real life.

The program takes messy user input, cleans it, validates products, asks for quantity, and generates a final invoice.

---

##  Features

* Cleans user input using `strip()` and `lower()`
* Handles messy input like:

  * `" apple "`
  * `"MILK"`
  * `"bread"`
* Supports multiple items separated by comma
* Asks quantity for each product (only once)
* Merges duplicate items automatically
* Calculates total bill
* Displays unavailable items

---

##  Example Input

```
apple, apple, milk, bread, chocolate
```

---

##  Example Output

```
How many Apple do you want? 2
How many Milk do you want? 1
How many Bread do you want? 3

--------INVOICE--------

Apple x2 : ₹100
Milk x1 : ₹30
Bread x3 : ₹120

----------------------
Total : ₹250
----------------------

Unavailable Items:
Chocolate
```

---

##  How It Works

1. User enters items separated by comma
2. Input is cleaned using:

   * `strip()`
   * `lower()`
3. Duplicate items are removed while keeping order
4. Program asks quantity for each item
5. Stores data in dictionary (`item : quantity`)
6. Calculates total price
7. Prints invoice

---

##  Concepts Used

* Lists
* Dictionaries
* Loops (`for`)
* Conditionals (`if-else`)
* String methods:

  * `strip()`
  * `lower()`
  * `title()`
* Dictionary methods:

  * `get()`
* List methods:

  * `append()`

---

##  How to Run

1. Install Python
2. Open VS Code or any editor
3. Copy the code into a `.py` file
4. Run the file

```
python filename.py
```

---

##  Future Improvements

* Add discount system
* Add GST calculation
* Add stock management
* Save bill to file

---

##  Real World Use

* Supermarket billing systems
* E-commerce cart logic
* POS (Point of Sale) software

---


