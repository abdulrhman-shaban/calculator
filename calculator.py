"""Simple console calculator with input validation."""

OPERATIONS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b,
}


def calculate(a, b, op):
    """Return the result of `a op b`. Raises ZeroDivisionError / ValueError."""
    if op not in OPERATIONS:
        raise ValueError(f"Unsupported operation: {op!r}")
    if op == "/" and b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return OPERATIONS[op](a, b)


def read_number(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print("  Invalid number, please try again.")


def read_operation():
    """Keep asking until the user enters a valid operator."""
    while True:
        op = input("Operation (+, -, *, /): ").strip()
        if op in OPERATIONS:
            return op
        print("  Invalid operation, choose one of + - * /")


def main():
    print("=== Calculator ===")
    while True:
        a = read_number("First number: ")
        b = read_number("Second number: ")
        op = read_operation()
        try:
            result = calculate(a, b, op)
            print(f"\n  {a:g} {op} {b:g} = {result:g}\n")
        except ZeroDivisionError as err:
            print(f"\n  Error: {err}\n")
        if input("Another calculation? (y/n): ").strip().lower() != "y":
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
