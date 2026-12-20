# Name: Abhinav Kumar | Roll No.: RU-25-10043 | Unit: 2 | Question: 2.3
"""Scientific calculator with exception handling and calculation history."""

import math

class NegativeSqrtError(Exception):
    pass

history = []

def calculate(operation, a, b=None):
    if operation == "add": return a + b
    if operation == "subtract": return a - b
    if operation == "multiply": return a * b
    if operation == "divide": return a / b
    if operation == "power": return a ** b
    if operation == "sqrt":
        if a < 0: raise NegativeSqrtError("Square root of a negative number is not real.")
        return math.sqrt(a)
    if operation == "log":
        if a <= 0: raise ValueError("Logarithm input must be positive.")
        return math.log(a)
    if operation == "sin": return math.sin(math.radians(a))
    if operation == "cos": return math.cos(math.radians(a))
    if operation == "tan": return math.tan(math.radians(a))
    raise ValueError("Unknown operation.")

while True:
    print("\nOperations: add, subtract, multiply, divide, power, sqrt, log, sin, cos, tan, history, exit")
    op = input("Operation: ").strip().lower()
    if op == "exit": break
    if op == "history":
        for item in history: print(item)
        continue
    try:
        a = float(input("First value: "))
        b = None
        if op in {"add", "subtract", "multiply", "divide", "power"}:
            b = float(input("Second value: "))
        result = calculate(op, a, b)
    except ZeroDivisionError:
        print("Error: division by zero.")
    except NegativeSqrtError as error:
        print("Custom error:", error)
    except (ValueError, OverflowError) as error:
        print("Calculation error:", error)
    else:
        entry = f"{op}({a}, {b}) = {result}"
        history.append(entry)
        print("Result:", result)
    finally:
        print("Audit: calculation attempt completed.")
