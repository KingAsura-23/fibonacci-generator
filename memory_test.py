import sys
from fibonacci_generator import fibonacci_gen

def fibonacci_list(n):
    result = []
    a, b = 0, 1
    for _ in range(n):
        result.append(a)
        a, b = b, a + b
    return result

count = 1000 # Example count for memory test

gen_memory = sys.getsizeof(fibonacci_gen(count))
list_memory = sys.getsizeof(fibonacci_list(count))
print("\n-------------------------------")
print("Memory Usage Comparison")
print("-------------------------------")
print(f"Generator size: {gen_memory} bytes")
print(f"List size:      {list_memory} bytes")
print("-------------------------------")
print("Generators are more memory-efficient!")