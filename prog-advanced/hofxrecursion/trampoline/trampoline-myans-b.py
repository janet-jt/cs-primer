def trampoline(f, n):
    result = f(n)
    while callable(result):
        result = result()
    return result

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

def fibonacci(n):
    a, b = 0, 1
    
    for i in range(0, n-1):
        a, b = b, a + b

    return b

def fibonacci_rec(n, a=0, b=1, acc=0):
    """
    if n <= 1:
        return n
    
    return fibonacci_rec(n-1) + fibonacci_rec(n-2)
    """
    if n == 0:
        return a

    if n == 1:
        return b

    return lambda: fibonacci_rec(n-1, b, acc + (a+b))
    

if __name__ == '__main__':

    assert trampoline(factorial_rec, 4) == factorial(4)
    assert trampoline(factorial_rec, 1000) == factorial(1000)

    assert trampoline(fibonacci_rec, 4) == fibonacci(4)
    assert trampoline(fibonacci_rec, 1000) == fibonacci(1000)

    print('ok')