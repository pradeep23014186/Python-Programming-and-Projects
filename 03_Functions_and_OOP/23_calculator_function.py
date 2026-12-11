def calculate(a, operator, b):
    if operator == "+":
        return a + b
    if operator == "-":
        return a - b
    if operator == "*":
        return a * b
    if operator == "/" and b != 0:
        return a / b
    raise ValueError("Unsupported operation or division by zero")

a = float(input("First number: "))
op = input("Operator (+, -, *, /): ")
b = float(input("Second number: "))
try:
    print(calculate(a, op, b))
except ValueError as error:
    print(error)
