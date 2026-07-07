# Stock Portfolio Tracker (Python)

## Overview

This project is a simple **Stock Portfolio Tracker** developed using Python. The program allows users to enter stock symbols and the number of shares they own, calculates the total investment value based on predefined stock prices, and displays a portfolio summary. It also provides an option to save the portfolio details to a text file.

## Features

* Stores predefined stock prices using a Python dictionary.
* Accepts stock symbols and quantities from the user.
* Calculates the total investment value automatically.
* Validates whether the entered stock symbol exists in the price list.
* Displays a complete portfolio summary.
* Optionally saves the portfolio summary to a text file.
* Demonstrates Python dictionaries, loops, file handling, and user input.

## How the Program Works

### 1. Store Stock Prices

The program begins by creating a dictionary containing stock symbols and their corresponding prices.

### 2. Initialize Portfolio

An empty dictionary is created to store the user's portfolio, and a variable is initialized to keep track of the total investment value.

### 3. Accept User Input

The program asks the user to enter:

* Stock symbol (e.g., AAPL, TSLA, MSFT)
* Number of shares owned

The input stock symbol is converted to uppercase to ensure consistency.

### 4. Validate Stock Symbol

The program checks whether the entered stock symbol exists in the predefined price list.

* If valid, the stock and quantity are added to the portfolio.
* The investment value for that stock is calculated and added to the total.
* If invalid, an appropriate error message is displayed.

### 5. Display Portfolio Summary

After all stock details have been entered, the program displays:

* Each stock symbol
* Number of shares owned
* Total investment value of the portfolio

### 6. Save Portfolio (Optional)

The program includes an option to save the portfolio summary into a text file named **portfolio_summary.txt**. If enabled, the portfolio details and total investment value are written to the file.

## Concepts Used

* Python Dictionaries
* User Input
* Conditional Statements
* Loops
* Arithmetic Operations
* File Handling
* String Methods

## Sample Input

```text
Enter stock symbol #1: AAPL
Enter quantity for AAPL: 10

Enter stock symbol #2: TSLA
Enter quantity for TSLA: 5

Enter stock symbol #3: MSFT
Enter quantity for MSFT: 8
```

## Sample Output

```text
AAPL: 10 shares at $180 each
TSLA: 5 shares at $250 each
MSFT: 8 shares at $420 each

Portfolio Summary
AAPL: 10 shares
TSLA: 5 shares
MSFT: 8 shares

Total Investment Value: $6410
```

## Learning Outcomes

This project helps beginners understand:

* How to use dictionaries to store and retrieve data.
* How to collect and validate user input.
* How to perform calculations using Python.
* How to organize data into a portfolio summary.
* How to save program output to a text file.
* Basic concepts of investment portfolio management using Python.

## Applications

* Personal investment tracking.
* Portfolio value calculation.
* Financial record management.
* Learning dictionary-based data storage.
* Beginner-level Python finance projects.
