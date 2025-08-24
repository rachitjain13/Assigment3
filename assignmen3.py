# TASK 1
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)
num = int(input("Enter a number ; "
                ""))
result = factorial(num)
print(f"Factorial of {num} is: {result}")

# TASK 2
import math


def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

num = int(input("Enter a number: "))
square_root = math.sqrt(num)
logarithm = math.log(num)   # natural log (base e)
sine_value = math.sin(num)
fact_value = factorial(num)

print(f"\nSquare root: {square_root}")
print(f"Logarithm: {logarithm}")
print(f"Sine: {sine_value}")
print(f"Factorial: {fact_value}")
