
# Day 04 - Python Functions

## 1. What are Python Functions?

A function is a reusable block of code that performs a specific task. Functions help reduce code repetition and make programs easier to understand.

In Python, we define a function using the `def` keyword.

Example:
```python
def greet():
    print("Hello, Welcome to Python!")

greet()
```

## 2. Parameters vs Arguments

- **Parameters:** Variables mentioned in the function definition.
- **Arguments:** Actual values passed to a function when it is called.

Example:
```python
def greet(name):  # name is a parameter
    print("Hello", name)

greet("Kannika")  # "Kannika" is an argument
```

## 3. Difference Between print() and return

- **print():** Displays output on the screen.
- **return:** Sends a value back from a function so it can be used later.

Example:
```python
def add(a, b):
    return a + b

result = add(10, 20)
print(result)
```

## 4. Exercises

### Exercise 1: Addition Using Functions
Created a function that accepts two numbers, adds them, and returns their sum.

### Exercise 2: Even or Odd
Created a function that accepts a number and checks whether it is even or odd using the modulo operator (%).

## 5. How to Run the Python File

Open the terminal in VS Code and navigate to the Day-04 folder.

Run the Python file using:

```bash
py functions.py
```

Alternatively:

```bash
python functions.py
```

## Key Learnings

- Understanding Python functions.
- Using the def keyword.
- Difference between parameters and arguments.
- Difference between print() and return.
- Creating reusable functions.
- Practising problem-solving using functions.
