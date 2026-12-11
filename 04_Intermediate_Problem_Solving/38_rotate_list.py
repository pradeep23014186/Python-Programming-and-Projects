values = list(map(int, input("Numbers: ").split()))
k = int(input("Rotate right by: "))
if values:
    k %= len(values)
    values = values[-k:] + values[:-k] if k else values
print(values)
