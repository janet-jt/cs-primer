def reduce(f, xs, init=None):
    xs = iter(xs)
    singleVal = next(xs) if init is None else init
    for x in xs:
        singleVal = f(singleVal, x)
    
    return singleVal

def product(nums):
    return reduce(lambda acc, x: acc * x, nums, 1)

def my_map(f, xs):
    newList = []
    def g(ys, x):
        ys.append(f(x))
        return ys
    
    return reduce(g, xs, [])

def my_filter(f, xs):
    def g(ys, x):
        if f(x):
            ys.append(x)
        return ys
    
    return reduce(g, xs, [])


def my_zip(*iters):
    itersEachLen = ()
    for item in iters:
        itersEachLen = itersEachLen + (len(item),)
    
    minLen = min(itersEachLen)

    def g(out, it):
        for j, x in enumerate(it):
            if j < minLen:
                out[j].append(x)
            else:
                break
        return out
    
    return reduce(g, iters, [[] for _ in range(minLen)])
    
if __name__ == "__main__":
    import doctest
    doctest.testmod()
    print('ok')
