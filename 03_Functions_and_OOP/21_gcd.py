def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)

x, y = map(int, input("Enter two integers: ").split())
print(gcd(x, y))
