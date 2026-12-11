from functools import wraps
from time import perf_counter

def measure_time(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        start = perf_counter()
        result = function(*args, **kwargs)
        elapsed = perf_counter() - start
        print(f"Execution time: {elapsed:.6f} seconds")
        return result
    return wrapper

@measure_time
def calculate_total(limit):
    return sum(range(limit))

limit = int(input("Enter limit: "))
print("Total:", calculate_total(limit))
