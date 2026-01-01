# 1. Write a recursive python function to calculate sum of first N natural numbers
def sum_natural(n):
    if n == 0:
        return 0
    return n + sum_natural(n - 1)

# Example
print(sum_natural(5))  # Output: 15


# 2. Write a recursive python function to calculate sum of first N odd natural numbers
def sum_odd(n):
    if n == 0:
        return 0
    return (2 * n - 1) + sum_odd(n - 1)

# Example
print(sum_odd(4))  # Output: 16


# 3. Write a recursive python function to calculate sum of first N even natural numbers
def sum_even(n):
    if n == 0:
        return 0
    return (2 * n) + sum_even(n - 1)

# Example
print(sum_even(4))  # Output: 20


# 4. Write a recursive python function to calculate sum of squares of first N natural numbers
def sum_squares(n):
    if n == 0:
        return 0
    return n * n + sum_squares(n - 1)

# Example
print(sum_squares(3))  # Output: 14


# 5. Write a recursive python function to calculate sum of cubes of first N natural numbers
def sum_cubes(n):
    if n == 0:
        return 0
    return n ** 3 + sum_cubes(n - 1)

# Example
print(sum_cubes(3))  # Output: 36


# 6. Write a recursive python function to calculate the factorial of a number.
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

# Example
print(factorial(5))  # Output: 120


# 7. Write a recursive python function to calculate sum of the digits of a given number
def sum_digits(n):
    if n == 0:
        return 0
    return n % 10 + sum_digits(n // 10)

# Example
print(sum_digits(1234))  # Output: 10

# 8. Write a recursive python function to print binary of a given decimal number.
def print_binary(n):
    if n > 1:
        print_binary(n // 2)
    print(n % 2, end="")

# Example
print_binary(10)  # Output: 1010

# 9. Write a recursive python function to print octal of a given decimal number
def print_octal(n):
    if n > 7:
        print_octal(n // 8)
    print(n % 8, end="")

# Example
print_octal(65)  # Output: 101

# 10. Write a recursive python function to find the Nth term of the Fibonacci series.
def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

# Example
print(fibonacci(6))  # Output: 8

# COMPLETE ASSIGNMENT 22