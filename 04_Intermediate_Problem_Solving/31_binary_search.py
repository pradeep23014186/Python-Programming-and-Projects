def binary_search(values, target):
    low, high = 0, len(values) - 1
    while low <= high:
        mid = (low + high) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

values = sorted(map(int, input("Enter numbers: ").split()))
target = int(input("Target: "))
print(binary_search(values, target))
