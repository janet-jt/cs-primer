def printVec(*num):
    return f'<{num[0]}, {num[1]}>'

def magnitude(*num):
    return (num[0][0]**2 + num[0][1]**2)**0.5

def multiply(*num):
    if type(num[0]) is int or type(num[1]) is int :
        x, y = 0, 1
        if len(num[0]) == 1:
            x, y = 1, 0
        return printVec(num[x][0]*num[y], num[x][1]*num[y])
    else:
        return printVec(*(num1 * num2 for num1, num2 in zip(num[0], num[1])))

def equal(*num):
    return num[0] == num[1]

def add(*num):
    return printVec(*(num1 + num2 for num1, num2 in zip(num[0], num[1])))

def sub(*num):
    return printVec(*(num1 - num2 for num1, num2 in zip(num[0], num[1])))

def negative(*num):
    return printVec(-num[0][0],-num[0][1])


if __name__ == '__main__':
    v1 = (3, 2)
    v2 = (1, 1)
    v3 = (3, 4)
    v4 = (3, 4)

    assert magnitude(v2) == 2**0.5
    assert magnitude(v3) == 5
    assert multiply(v1,2) == printVec(6, 4)
    assert multiply(v1,v3) == printVec(9, 8)
    assert add(v1,v2) == printVec(4, 3)
    assert sub(v1,v2) == printVec(2, 1)
    assert negative(v1) == printVec(-3, -2)

    print('ok')

    """
    print(magnitude(v2))
    print(magnitude(v3))
    print(equal(v3,v4))
    print(add(v1,v2))
    print(sub(v1,v2))
    print(multiply(v1,2))
    print(multiply(v1,v3))
    print(negative(v1))
    """