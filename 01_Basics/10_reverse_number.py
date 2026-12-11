n = int(input("Enter an integer: "))
sign = -1 if n < 0 else 1
value = int(str(abs(n))[::-1])
print(sign * value)
