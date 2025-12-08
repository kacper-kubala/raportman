# raportman

# 💰 Simple Expense Tracker CLI

A command-line tool written in Python to track daily expenses, calculate statistics, and maintain a persistent purchase history.

> **Note:** This is an educational project built from scratch to master Python fundamentals like loops, file handling, and data structures.

## 🚀 Features

* **Interactive Data Entry:** Continuously adds products until the user decides to stop.
* **Smart Input Handling:** Automatically corrects regional formats (converts commas `,` to dots `.`) to prevent errors.
* **Data Persistence:**
    * Automatically saves transaction history to a local file (`database.txt`) with precise timestamps.
    * Loads and displays past spending history upon launch.
* **Financial Insights:**
    * Calculates the total sum of the shopping session.
    * Identifies the most expensive item and calculates its percentage share of the total cost.

## 🛠️ Concepts & Technologies Used

This project was built using Python's standard library (no external dependencies). It demonstrates the understanding of:

* **Control Flow:** Using `while` loops for input and `for` loops for data processing.
* **File I/O:** Implementing persistent storage using `with open(...)` context managers (Read/Append modes).
* **Error Handling:** Using `try...except` blocks to handle "first run" scenarios (missing database file).
* **Data Structures:** storing data in `lists` and using `zip()` to iterate over multiple lists simultaneously.
* **Standard Library:** Using the `datetime` module for time-stamping entries.
* **String Manipulation:** Formatting f-strings (`:.2f`) and sanitizing user input (`.replace()`, `.strip()`).

## 💻 How to Run

1. Ensure you have Python installed.
2. Clone this repository or download the script.
3. Run the application in your terminal:

```bash
python main.py

Follow the on-screen instructions. Type stop when you are done adding items.

📝 Example Output

📜 --- HISTORICAL REPORTS ---
On 08/12/2025, 10:15:00 you spent: 120.50 zl.
-----------------------------

What did you buy? Milk
How much was it? 4.50
Add another product!
...
============================
Sum of today's shopping is: 10.70
For Milk you paid: 4.50
For Bread you paid: 6.20
The most expensive product is 57.94% of all the expenses.

#Created by Kacper Kubała