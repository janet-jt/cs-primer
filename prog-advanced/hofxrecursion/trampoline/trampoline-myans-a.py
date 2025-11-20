def trampoline(f, n):
    result = f(n) # first: acc (1) * n (4): 4
    for i in range(1, n+1):
        result = result() # second: acc (4) * n (3): 12, so on...
    return result

def factorial_rec(n, acc=1):
    if n == 0:
        print(f'acc ({acc}) - n ({n}): {acc}')
        return acc
    else:
        print(f'acc ({acc}) * n ({n}): {acc * n}')
        return lambda: factorial_rec(n-1, acc * n)

def factorial(n):
    total = 1
    for i in range(1, n+1):
        total *= i
    return total

if __name__ == '__main__':
    
    assert trampoline(factorial_rec, 4) == factorial(4)
    
    # assert trampoline(factorial_rec, 1000) == factorial(1000)

    print('ok')

    ### Reach the default limit of recursion [Error: maximum recursion depth exceeded]
    #       => set limit: sys.setrecursionlimit(1000)
    # print(factorial_rec(1000))

    # print(factorial(1000)) #allow to use iterative


