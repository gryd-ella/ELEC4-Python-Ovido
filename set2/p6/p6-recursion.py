# Name: Mariella Ovido
# Section: IV-BSIT C
# Activity: P6 - Recursion Toolkit

# Base Case: factorial(0) = 1
# Recursive Call: n * factorial(n - 1)
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


# Base Case: fibonacci(0)=0, fibonacci(1)=1
# Recursive Call: fibonacci(n-1) + fibonacci(n-2)
def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base Case: sum_numbers(1) = 1
# Recursive Call: n + sum_numbers(n - 1)
def sum_numbers(n):
    if n == 1:
        return 1
    return n + sum_numbers(n - 1)


# Base Case: empty list returns False
# Recursive Call: search remaining items
def search(items, target):
    if len(items) == 0:
        return False

    if items[0] == target:
        return True

    return search(items[1:], target)


def display_fibonacci_terms(n, current=0):
    if current == n:
        return

    print(fibonacci(current), end=" ")
    display_fibonacci_terms(n, current + 1)


while True:

    print("\n===== RECURSION TOOLKIT =====")
    print("1. Factorial")
    print("2. Fibonacci")
    print("3. Sum Numbers")
    print("4. Search")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        number = int(input("Enter a number: "))
        print(f"Factorial of {number} = {factorial(number)}")

    elif choice == "2":

        number = int(input("Enter number of terms: "))

        print("Fibonacci Sequence:")
        display_fibonacci_terms(number)
        print()

        if number > 0:
            print(
                f"{number}th Fibonacci value = {fibonacci(number - 1)}"
            )

    elif choice == "3":

        number = int(input("Enter a number: "))
        print(f"Sum from 1 to {number} = {sum_numbers(number)}")

    elif choice == "4":

        items = input(
            "Enter values separated by spaces: "
        ).split()

        target = input("Enter target value: ")

        if search(items, target):
            print("Target found.")
        else:
            print("Target not found.")

    elif choice == "5":

        print("Program terminated.")
        break

    else:
        print("Invalid choice.")

