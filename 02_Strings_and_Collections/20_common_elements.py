first = set(map(int, input("First list: ").split()))
second = set(map(int, input("Second list: ").split()))
print(sorted(first & second))
