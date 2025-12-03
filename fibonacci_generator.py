def fibonacci_gen(n):
    # generate n Fibonacci numbers lazily using yield
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b
