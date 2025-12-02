# Raportman

# 💰 RaportMan - Simple Expense Tracker

![Python](https://img.shields.io/badge/Python-3.x-blue)
![License](https://img.shields.io/badge/License-Unlicensed-lightgrey)

## 🎯 Project Goal: Learning & Fundamentals

This project, **RaportMan**, serves primarily as a **learning exercise** for practicing fundamental programming concepts in Python. It is a simple, command-line utility designed to help solidify skills in:

* Handling user input (`input()`).
* Basic data structures (lists).
* File I/O operations (writing to a file).
* Function definition and calling.
* String formatting and basic arithmetic calculations.

## 📌 About the Project

`RaportMan` is a minimalist Python script for quick daily expense logging. The application prompts the user for the name and price of purchased items, calculates the total expenditure, and saves the summary (total sum and date/time) into a local text file.

### Current Features:
* **CLI Interface:** Simple, sequential command-line interaction.
* **Expense Summary:** Calculates the sum of current session's expenses.
* **Data Persistence (Basic):** Appends the total spending and timestamp to a local `database.txt` file.
* **Analytical Insight:** Identifies the single most expensive item and calculates its percentage contribution to the total spending.

## 🛠 Setup and Running

The project is built solely using Python's standard library and requires no external dependencies.

### Prerequisites:
* Python 3.x

### Execution:

1.  Ensure the `raportman.py` file is saved locally.
2.  Open your terminal or command prompt and navigate to the project directory.
3.  Run the script using the command:

💡 How to Use

    Upon running, the script will prompt you to enter the name and price for each purchase.

    After each entry, you will be asked if you want to add another item (Another one?).

    To finish the input process, simply type stop when prompted.

    The script will display a detailed summary of your spending and automatically update the database.txt file.

Example Interaction:

What did you buy? Bread
How much was it? 4.50
Add another product!
Another one?
What did you buy? Milk
How much was it? 3.20
Add another product!
Another one? stop
============================
Sum of today's shopping is: 7.70
For Bread you paid: 4.50
For Milk you paid: 3.20
The most expensive product is 58.44% of all the expenses.

📂 Project Structure

The current structure is straightforward:

    raportman.py: Contains the application's core logic for data input, processing, and output.

    database.txt: The file automatically created/appended to, storing historical spending totals.
