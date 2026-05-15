def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def main():
    print("Simple Calculator")
    print("-----------------")
    print("Operations: +  -  *  /")

    a = float(input("Enter first number: "))
    op = input("Enter operation (+, -, *, /): ").strip()
    b = float(input("Enter second number: "))

    ops = {"+": add, "-": subtract, "*": multiply, "/": divide}

    if op not in ops:
        print("Unknown operation.")
        return

    try:
        result = ops[op](a, b)
        print(f"Result: {a} {op} {b} = {result}")
    except ValueError as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
