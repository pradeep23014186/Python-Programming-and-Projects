n = abs(int(input("Enter an integer: ")))
total = 0
while n:
    total += n % 10
    n //= 10
print("Sum of digits:", total)
