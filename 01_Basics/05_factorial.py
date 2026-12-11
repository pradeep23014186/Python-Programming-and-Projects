n = int(input("Enter a non-negative integer: "))
if n < 0:
    print("Factorial is not defined for negative numbers")
else:
    result = 1
    for value in range(2, n + 1):
        result *= value
    print(result)
