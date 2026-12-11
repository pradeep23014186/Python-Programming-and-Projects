def generate_subsets(values, index=0, current=None):
    if current is None:
        current = []
    if index == len(values):
        print(current)
        return
    generate_subsets(values, index + 1, current)
    generate_subsets(values, index + 1, current + [values[index]])

values = input("Enter items separated by spaces: ").split()
generate_subsets(values)
