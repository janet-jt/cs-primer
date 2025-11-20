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

if __name__ == '__main__':
    
    assert trampoline(factorial_rec, 4) == factorial(4)
    assert trampoline(factorial_rec, 1000) == factorial(1000)

    print('ok')

