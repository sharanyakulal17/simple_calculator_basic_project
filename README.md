# Simple Calculator

A command-line calculator written in Python that performs basic operations and keeps a history of your calculations.

I coded this project myself while learning Python.

## Features

- Six operations: addition, subtraction, multiplication, division, modulus and exponent
- Works with whole and decimal numbers
- Input validation for name, menu choice and numbers
- Handles division and modulus by zero
- Calculate again without restarting
- Shows your calculation history at the end

## Requirements

- Python 3
- No external libraries

## How to Run

Open a terminal in the project folder and run:

```bash
python calculator.py
```

## How to Use

1. Enter your name.
2. Choose an operation from 1 to 6.
3. Enter the first and second numbers.
4. Enter `y` to calculate again, or `n` to exit and see your history.

## Sample Output

```text
Enter your name: Asha
1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Modulus
6. Exponent
Asha Enter a choice(1-6): 1
Asha Enter a first number: 10
Asha Enter a second number: 5
Sum: 15.0
Asha Do you want to calculate again? (y/n):n
Thankyou Asha
Calculation History
10.0 + 5.0 = 15.0
```

## Concepts Used

Functions, loops, conditional statements, exception handling, f-strings, lists and string methods.
