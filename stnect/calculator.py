def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Error: Division by zero is not allowed.")
    return a / b

def calculator():
    print("=" * 40)
    print("      SYNENT PYTHON TASK 1: CLI CALCULATOR")
    print("=" * 40)
    print("Select an operation:")
    print("  1. Addition (+)")
    print("  2. Subtraction (-)")
    print("  3. Multiplication (*)")
    print("  4. Division (/)")
    print("  5. Exit")
    print("-" * 40)

    while True:
        choice = input("\nEnter choice (1-5): ").strip()

        if choice == '5':
            print("Exiting calculator. Good luck with your internship tasks!")
            break

        if choice not in ('1', '2', '3', '4'):
            print("Invalid choice. Please enter a number between 1 and 5.")
            continue

        # Get numeric inputs with error handling
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter valid numbers only.")
            continue

        try:
            if choice == '1':
                result = add(num1, num2)
                op_symbol = "+"
            elif choice == '2':
                result = subtract(num1, num2)
                op_symbol = "-"
            elif choice == '3':
                result = multiply(num1, num2)
                op_symbol = "*"
            elif choice == '4':
                result = divide(num1, num2)
                op_symbol = "/"

            print(f"Result: {num1} {op_symbol} {num2} = {result}")

        except ValueError as e:
            print(e)

        print("-" * 40)

if __name__ == "__main__":
    calculator()