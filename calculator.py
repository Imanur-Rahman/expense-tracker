"""A simple command-line calculator."""

import operator

OPERATIONS = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
    "**": operator.pow,
    "%": operator.mod,
}


def calculate(a, op, b):
    if op not in OPERATIONS:
        raise ValueError(f"Unknown operator: {op}")
    if op in ("/", "%") and b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return OPERATIONS[op](a, b)


def main():
    print("Calculator. Enter e.g. '3 + 4'. Operators: + - * / ** %. Type 'q' to quit.")
    while True:
        line = input("> ").strip()
        if line.lower() in ("q", "quit", "exit"):
            break
        parts = line.split()
        if len(parts) != 3:
            print("Format: <number> <operator> <number>")
            continue
        try:
            result = calculate(float(parts[0]), parts[1], float(parts[2]))
        except (ValueError, ZeroDivisionError) as e:
            print(f"Error: {e}")
            continue
        print(int(result) if result == int(result) else result)


if __name__ == "__main__":
    main()
