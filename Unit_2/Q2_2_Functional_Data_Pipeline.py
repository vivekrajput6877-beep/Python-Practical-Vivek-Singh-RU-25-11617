# Name: Abhinav Kumar | Roll No.: RU-25-10043 | Unit: 2 | Question: 2.2
"""Recursive toolkit, scope demonstration and lambda/filter/map data pipeline."""

operations = 0

def fibonacci(n):
    if n < 0: raise ValueError("n must be non-negative")
    if n <= 1: return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n < 0: raise ValueError("n must be non-negative")
    return 1 if n <= 1 else n * factorial(n - 1)

def recursive_sum(values):
    return 0 if not values else values[0] + recursive_sum(values[1:])

def binary_search(values, target, low=0, high=None):
    if high is None: high = len(values) - 1
    if low > high: return -1
    mid = (low + high) // 2
    if values[mid] == target: return mid
    if values[mid] > target: return binary_search(values, target, low, mid - 1)
    return binary_search(values, target, mid + 1, high)

def greet(name="Student"):
    return f"Hello, {name}!"

def describe_person(name, city):
    return f"{name} is from {city}."

def record_operation():
    global operations
    operations += 1
    local_note = "local variable"
    return local_note

while True:
    print("\n1. Fibonacci  2. Factorial  3. Recursive list sum")
    print("4. Binary search  5. Function arguments/scope  6. Data pipeline  0. Exit")
    choice = input("Choose: ").strip()
    try:
        if choice == "1":
            n = int(input("n: "))
            print([fibonacci(i) for i in range(n)])
        elif choice == "2":
            print("Factorial:", factorial(int(input("n: "))))
        elif choice == "3":
            nums = list(map(int, input("Numbers separated by spaces: ").split()))
            print("Sum:", recursive_sum(nums))
        elif choice == "4":
            nums = sorted(map(int, input("Sorted numbers separated by spaces: ").split()))
            target = int(input("Target: "))
            print("Index:", binary_search(nums, target))
        elif choice == "5":
            print(greet(), greet("Abhinav"))
            print(describe_person(city="Patna", name="Abhinav"))
            print("Scope demo:", record_operation(), "| global operation count:", operations)
        elif choice == "6":
            nums = list(map(float, input("Enter numbers separated by spaces: ").split()))
            cleaned = list(filter(lambda x: x >= 0, nums))
            evens = list(filter(lambda x: x % 2 == 0, cleaned))
            squared = list(map(lambda x: x ** 2, evens))
            discounted = list(map(lambda x: round(x * 0.9, 2), evens))
            print("Cleaned:", cleaned, "Evens:", evens)
            print("Squared:", squared, "After 10% discount:", discounted)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
    except (ValueError, RecursionError) as error:
        print("Input/error:", error)
