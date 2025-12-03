from fibonacci_generator import fibonacci_gen

count = int(input("How many Fibonacci numbers do you want? "))

for i, num in enumerate(fibonacci_gen(count), start=1):
    print(f"Fibonacci #{i}: {num}")
    