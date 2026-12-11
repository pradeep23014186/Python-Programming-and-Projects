def binary_search(values, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if values[mid] < target:
        return binary_search(values, target, mid + 1, high)
    return binary_search(values, target, low, mid - 1)

values = sorted(map(int, input("Numbers: ").split()))
target = int(input("Target: "))
print(binary_search(values, target, 0, len(values) - 1))
