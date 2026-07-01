def calculate(a, b, op):
    """Perform the calculation and return the result. Raises ValueError on bad op."""
    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return a / b
    else:
        raise ValueError(f"Unknown operator: {op}")


def get_number(prompt):
    """Keep asking until the user gives a valid number."""
    while True:
        value = input(prompt).strip()
        try:
            return float(value)
        except ValueError:
            print("That's not a valid number. Try again.")


def main():
    print("=== Simple Calculator ===")
    print("Operators: + - * /")
    print("Type 'exit' at any time to quit.\n")

    while True:
        op = input("Enter operator (+, -, *, /) or 'exit': ").strip()
        if op.lower() == 'exit':
            print("Goodbye!")
            break

        if op not in ('+', '-', '*', '/'):
            print("Invalid operator. Please choose from + - * /\n")
            continue

        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")

        try:
            result = calculate(a, b, op)
            print(f"Result: {a} {op} {b} = {result}\n")
        except ZeroDivisionError as e:
            print(f"Error: {e}\n")


if __name__ == "__main__":
    main()