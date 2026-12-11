values = list(map(int, input("Enter numbers: ").split()))
for i in range(len(values)):
    smallest = i
    for j in range(i + 1, len(values)):
        if values[j] < values[smallest]:
            smallest = j
    values[i], values[smallest] = values[smallest], values[i]
print(values)
