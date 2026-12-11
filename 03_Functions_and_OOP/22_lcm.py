def lcm(a, b):
    if a == 0 or b == 0:
        return 0
    x, y = abs(a), abs(b)
    while y:
        x, y = y, x % y
    return abs(a * b) // x

a, b = map(int, input("Enter two integers: ").split())
print(lcm(a, b))
