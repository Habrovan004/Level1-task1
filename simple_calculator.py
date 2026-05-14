# ============================================================
#  Simple Calculator
#  Operations: Addition, Subtraction, Multiplication, Division
# ============================================================

def add(a, b):
    """Return the sum of a and b."""
    return a + b

def subtract(a, b):
    """Return the difference of a and b."""
    return a - b

def multiply(a, b):
    """Return the product of a and b."""
    return a * b

def divide(a, b):
    """Return the quotient of a and b. Raises ValueError on division by zero."""
    if b == 0:
        raise ValueError("Error: Division by zero is not allowed.")
    return a / b


def get_number(prompt):
    """Prompt the user until a valid number is entered."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  Invalid input. Please enter a numeric value.")


def get_operation():
    """Prompt the user to select a valid operation."""
    operations = {
        '1': ('+', 'Addition'),
        '2': ('-', 'Subtraction'),
        '3': ('*', 'Multiplication'),
        '4': ('/', 'Division'),
    }
    print("\n  Select an operation:")
    for key, (symbol, name) in operations.items():
        print(f"    {key}. {name} ({symbol})")

    while True:
        choice = input("\n  Enter choice (1/2/3/4): ").strip()
        if choice in operations:
            return operations[choice]
        print("  Invalid choice. Please enter 1, 2, 3, or 4.")


def calculate(symbol, a, b):
    """Dispatch to the correct function based on the operator symbol."""
    if symbol == '+':
        return add(a, b)
    elif symbol == '-':
        return subtract(a, b)
    elif symbol == '*':
        return multiply(a, b)
    elif symbol == '/':
        return divide(a, b)


def format_result(value):
    """Display integers without a decimal point, floats up to 10 sig. figures."""
    return int(value) if value == int(value) else f"{value:.10g}"


def main():
    print("=" * 40)
    print("        Simple Calculator")
    print("=" * 40)

    while True:
        # --- Input ---
        print()
        a = get_number("  Enter first number : ")
        b = get_number("  Enter second number: ")

        # --- Operation ---
        symbol, name = get_operation()

        # --- Calculate ---
        try:
            result = calculate(symbol, a, b)
            print(f"\n  {format_result(a)} {symbol} {format_result(b)} = {format_result(result)}")
        except ValueError as e:
            print(f"\n  {e}")

        # --- Repeat? ---
        print()
        again = input("  Perform another calculation? (yes/no): ").strip().lower()
        if again not in ('yes', 'y'):
            print("\n  Goodbye!\n")
            break


if __name__ == "__main__":
    main()