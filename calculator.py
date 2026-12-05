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
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Error: Please enter a valid number!")

def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero!")
    return a / b

def modulus(a, b):
    if b == 0:
        raise ZeroDivisionError("Modulus by zero is not allowed!")
    return a % b

def power(a, b):
    try:
        return a ** b
    except OverflowError:
        print("Error: Result is too large!")
        return None

def square_root(a):
    if a < 0:
        raise ValueError("Cannot calculate square root of negative number!")
    return math.sqrt(a)

def calculate(choice):
    try:
        if choice == 7:
            a = get_number("Enter a number: ")
            result = square_root(a)
            print("Result:", result)
            return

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
        else:
            print("Invalid operation!")
            return

        if result is not None:
            print("Result:", result)

    except ZeroDivisionError as e:
        print("Math Error:", e)
    except ValueError as e:
        print("Value Error:", e)
    except OverflowError:
        print("Error: Number is too large!")
    except Exception as e:
        print("Unexpected Error:", e)

def main():
    print("Welcome to Python Calculator!")

    while True:
        display_menu()

        try:
            choice = int(input("Select an operation (1-8): "))

            if choice == 8:
                print("Calculator closed.")
                break

            if choice < 1 or choice > 8:
                print("Error: Invalid menu choice!")
                continue

            calculate(choice)

        except ValueError:
            print("Error: Enter a valid menu number!")

        except KeyboardInterrupt:
            print("\nCalculator interrupted.")
            break

if __name__ == "__main__":
    main()
