# Fibonacci Sequence Generator
import sys
def fibonacci_gen(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

# --------------------------------------------
# User Input
# --------------------------------------------
print("Fibonacci Sequence Generator")
print("=============================")

count = int(input("\nHow many Fibonacci numbers do you want?"))
print("\nGenerating Fibonacci sequence...\n")

for i, num in enumerate(fibonacci_gen(count), start=1):
    print(f"Fibonacci #{i}: {num}")

print("\nGeneration complete!")
# --------------------------------------------
# Memory Comparison
# --------------------------------------------

def fibonacci_list(n):
    result = []
    a, b = 0, 1
    for _ in range(n):
        result.append(a)
        a, b = b, a + b
    return result

gen_memory = sys.getsizeof(fibonacci_gen(count))
list_memory = sys.getsizeof(fibonacci_list(count))
print("\n-------------------------------")
print("Memory Usage Comparison")
print("-------------------------------")
print(f"Generator size: {gen_memory} bytes")
print(f"List size:      {list_memory} bytes")
print("-------------------------------")
print("Generators are more memory-efficient!")