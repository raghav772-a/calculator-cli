# calculator.py

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! Division by zero."
    return x / y


def calculator():
    print("=== Simple CLI Calculator ===")
    print("Operations: + (Add), - (Subtract), * (Multiply), / (Divide)")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("Enter calculation (e.g., 10 + 5): ")

        if user_input.lower() == "exit":
            print("Exiting calculator. Goodbye!")
            break

        try:
            parts = user_input.split()
            if len(parts) != 3:
                raise ValueError("Invalid format. Use: number operator number")

            num1 = float(parts[0])
            operator = parts[1]
            num2 = float(parts[2])

            if operator == '+':
                result = add(num1, num2)
            elif operator == '-':
                result = subtract(num1, num2)
            elif operator == '*':
                result = multiply(num1, num2)
            elif operator == '/':
                result = divide(num1, num2)
            else:
                raise ValueError("Invalid operator. Use +, -, *, or /.")

            print("Result:", result)

        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    calculator()
