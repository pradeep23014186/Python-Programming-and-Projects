numbers = list(map(int, input("Enter numbers: ").split()))
unique = sorted(set(numbers))
if len(unique) < 2:
    print("Second largest does not exist")
else:
    print("Second largest:", unique[-2])
