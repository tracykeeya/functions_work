# What is a function in Python?
# A function in Python is a reusable block of code that performs a specific task. It is defined using the `def` keyword, 
# followed by the function name and parentheses that may include parameters. 
# Functions help to organize code, 
# improve readability,
#  and allow for code reuse.


# Explain the difference between parameter and argument.
# A parameter is a variable defined in the function definition that acts as a placeholder for the value that will be passed to the function.
# An argument, on the other hand, is the actual value that is passed to the function when it is called.

# 3. What does the return keyword do?
# The return keyword is used in a function to send back a value to the caller.


# 4. What is the output of this code?
def test(a, b=2):
    return a * b
print(test(3))

# B. Coding Practice
# Write a function to calculate the square of a number.
def square(num):
    return num * num

# Write a function that takes two numbers and returns their average.
def average(a, b):
    return (a + b) / 2

# Write a function that checks if a number is even or odd.


def even_or_odd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

# Write a function to find the factorial of a number.
def factorial(n):
    fact = 1
    for i in range(1, n+1):
        fact *= i
    return fact