items = list(map(int, input("Enter numbers: ").split()))
unique = list(dict.fromkeys(items))
print(unique)
