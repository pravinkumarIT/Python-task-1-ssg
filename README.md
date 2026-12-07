# Python-task-1-ssg
# Sum of Squares (1 to n)

A beginner Python project for my AI class that calculates the sum of squares of the numbers from 1 to n.

## Description
The program takes a number `n` from the user and finds:

1² + 2² + 3² + ... + n²

For example, if `n = 4`, the result is 1 + 4 + 9 + 16 = **30**.

## Features
- Takes input from the user
- Uses a loop to square and add each number
- Checks for invalid input (negative numbers or text)
- Verifies the answer using the mathematical formula

## Technologies Used
- Python 3 (no external libraries)

## How It Works
1. The user enters a number `n`.
2. The program checks that the input is a positive whole number.
3. It loops from 1 to n, squares each number, and adds it to a running total.
4. It also calculates the result using the formula n(n + 1)(2n + 1) / 6.
5. Both results are printed so they can be compared.

## How to Run
1. Install Python 3 from https://www.python.org
2. Clone this repository:
   ```
   git clone https://github.com/YOUR_USERNAME/REPO_NAME.git
   ```
3. Open the folder and run:
   ```
   python main.py
   ```

## Example Output
```
Enter n: 5
Sum of squares (loop): 55
Sum of squares (formula): 55
```

| n | Sum of squares |
|---|----------------|
| 1 | 1 |
| 3 | 14 |
| 5 | 55 |
| 10 | 385 |

## What I Learned
- Using `for` loops with `range()`
- Using the `**` power operator
- Handling errors with `try` and `except`
- Checking a result with a math formula

## Future Improvements
- Let the user try again without restarting the program
- Show each step (1 + 4 + 9 + ...)
- Add sum of cubes

## Author
Pravin
