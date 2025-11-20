def trampoline(f):
    # TODO have a kind of accumulator
    # keep calling the given function
    # until the return value (what we're setting to our accumulator)
    # is no longer a function
    # then return that value
    while callable(f):
        f = f()
    return f

def factorial_rec(n, acc=1):
    if n == 0:
        return acc
    else:
        return lambda: factorial_rec(n-1, acc * n)

def factorial(n):
    total = 1
    for i in range(1, n+1):
        total *= i
    return total

def fib_iter(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

def fib(n, a=0, b=1):
    if n == 0:
        return a
    return lambda: fib(n-1, b, a+b)

assert fib_iter(9) == trampoline(lambda: fib(9))

print ('ok')