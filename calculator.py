"""Simple console calculator (basic version)."""


def calculate(a, b, op):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        return a / b


def main():
    print("=== Calculator ===")
    while True:
        a = float(input("First number: "))
        b = float(input("Second number: "))
        op = input("Operation (+, -, *, /): ")
        print(f"Result: {calculate(a, b, op)}")
        if input("Another calculation? (y/n): ").lower() != "y":
            break


if __name__ == "__main__":
    main()
