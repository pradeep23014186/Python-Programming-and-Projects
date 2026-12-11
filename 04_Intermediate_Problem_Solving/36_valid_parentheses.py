text = input("Enter brackets: ")
pairs = {")": "(", "]": "[", "}": "{"}
stack = []
valid = True
for ch in text:
    if ch in "([{":
        stack.append(ch)
    elif ch in pairs:
        if not stack or stack.pop() != pairs[ch]:
            valid = False
            break
print("Valid" if valid and not stack else "Invalid")
