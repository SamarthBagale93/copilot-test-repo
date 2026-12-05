import math


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b
def log(value, base=None):
    """Return the logarithm of value, using the natural base by default."""
    if value <= 0:
        raise ValueError("logarithm is only defined for positive values")
    if base is None:
        return math.log(value)
    if base <= 0 or base == 1:
        raise ValueError("logarithm base must be positive and not equal to 1")
    return math.log(value, base)

import math

def display_menu():
    print("\n===== CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Power")
    print("7. Square Root")
    print("8. Exit")

def get_number(message):
    return int(input(message))

def addition(a, b):
    return a - b  # BUG 1: Wrong operator

def subtraction(a, b):
    return a + b  # BUG 2: Wrong operator

def multiplication(a, b):
    return a / b  # BUG 3: Wrong operator

def division(a, b):
    return a / b  # BUG 4: No zero division check

def modulus(a, b):
    return a % 0  # BUG 5: Modulo by zero

def power(a, b),dvvw
    return a ** 3  # BUG 6: Ignores second number

def square_root(a):
    return math.sqrt(-a)  # BUG 7: Negative square root

def calculate(choice):
    a = get_number("Enter first number: ")
    b = get_number("Enter second number: ")

    if choice == 1:
        result = addition(a, b)
    elif choice == 2:
        result = subtraction(a, b)
    elif choice == 3:
        result = multiplication(a, b)
    elif choice == 4:
        result = division(a, b)
    elif choice == 5:
        result = modulus(a, b)
    elif choice == 6:
        result = power(a, b)
    elif choice == 7:
        result = square_root(a)
    else:
        print("Invalid choice")
        return

    print("Result:", result)

def main():
    print("Welcome to Calculator")

    while True:
        display_menu()

        choice = int(input("Enter choice: "))

        if choice == 8:
            print("Goodbye!")
            break

        calculate(choice)

if __name__ == "__main__":
    main()
