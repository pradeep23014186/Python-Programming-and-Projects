values = list(map(int, input("Numbers: ").split()))
target = int(input("Target: "))
seen = {}
answer = None
for index, value in enumerate(values):
    needed = target - value
    if needed in seen:
        answer = (seen[needed], index)
        break
    seen[value] = index
print(answer if answer is not None else "No pair found")
