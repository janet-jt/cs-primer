
def reduce(f, xs, init=None):
    if init == None:
        singleVal = xs[0]
        xs = xs[1:]
    else:
        singleVal = init

    for x in xs:
        singleVal = f(singleVal, x)
    
    return singleVal 

def product(nums):
    productNum = 1
    for n in nums:
        productNum = n * productNum
    return(productNum)


def my_map(f, xs):
    newList = []
    for x in xs:
        newList.append(f(x))
    return newList

def my_filter(f, xs):
    newList = []
    for x in xs:
        if f(x):
            newList.append(x)
    return newList


def my_zip(*iters):
    zipped = []
    itersEachLen = ()
    for item in iters:
        itersEachLen = itersEachLen + (len(item),)
    
    minLen = min(itersEachLen)

    for i in range(minLen):
        zipItem = []
        for item in iters:
            zipItem.append(item[i])
        zipped.append(zipItem)
    return zipped


if __name__ == "__main__":
    import doctest
    doctest.testmod()
    print('ok')