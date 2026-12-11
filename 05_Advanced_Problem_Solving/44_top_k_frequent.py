from collections import Counter

values = input("Enter values separated by spaces: ").split()
k = int(input("How many frequent values? "))
counts = Counter(values)
print(counts.most_common(k))
