"""
Implement the following functions, at least enough to get the tests to pass.

Try implementing each from scratch, but also once you've implement reduce, try implementing
them in terms of reduce!

As stretch goals:

    - Add more tests, and have them pass
    - Increase the flexibility of each function, e.g. enable my_map to operate over any iterable type
    - Implement more functions in terms of what you already have, e.g. "flatten", "unique", "group_by" etc. See https://lodash.com/docs/ for a long list of interesting utility functions.
 """

def reduce(f, xs, init=None):
    """
    Apply the function f cummulatively to the items of xs, reducing to a single value.

    If initializer is provided, use it as the first value. Otherwise, use only the
    values in xs.

    if init == None:
        singleVal = xs[0]
        xs = xs[1:]
    else:
        singleVal = init

    for x in xs:
        singleVal = f(singleVal, x)
    
    return singleVal 

    >>> reduce(lambda acc, x: acc + x, [1, 2, 3, 4])
    10
    >>> def mirror(d, x):
    ...     d[x] = x
    ...     return d
    >>> reduce(mirror, ['foo', 'bar'], {})
    {'foo': 'foo', 'bar': 'bar'}
    >>> reduce(lambda acc, x: acc * x, [1, 2, 3, 4, 5])
    120
    >>> reduce(lambda acc, x: x if x > acc else acc, [3, 7, 2, 9, 5])
    9
    >>> reduce(lambda acc, x: acc + x, ['Hello', ' ', 'World', '!'])
    'Hello World!'
    """
    xs = iter(xs)
    singleVal = next(xs) if init is None else init
    for x in xs:
        singleVal = f(singleVal, x)
    
    return singleVal

def product(nums):
    """
    Return the product of the given numbers

    productNum = 1
    for n in nums:
        productNum *= n

    >>> product([2, 3])
    6
    >>> product([-1.0, -1.0, -1.0])
    -1.0
    >>> product([])
    1
    """
    return reduce(lambda acc, x: acc * x, nums, 1)

def my_map(f, xs):
    """
    Return a new list, with the function f applied to each item in the given list

    newList = []
    for x in xs:
        newList.append(f(x))
    return newList

    return [f(x) for x in xs]

    >>> my_map(lambda x: x * x, [1, 2, 3, 4])
    [1, 4, 9, 16]
    >>> my_map(lambda x: x + x, [1, 2, 3, 4])
    [2, 4, 6, 8]
    >>> my_map(lambda x: x*3, "abc")
    ['aaa', 'bbb', 'ccc']
    >>> d = {'a': 1, 'b': 2}
    >>> my_map(lambda x: x.upper(), d)
    ['A', 'B']
    """
    def g(ys, x):
        ys.append(f(x))
        return ys
    
    return reduce(g, xs, [])

def my_filter(f, xs):
    """
    Given a predicate function f (a function which returns True or False) and a list
    xs, return a new list with only the items of xs where f(x) is True

    newList = []
    for x in xs:
        if f(x):
            newList.append(x)
    return newList

    return [x for x in xs if f(x)]

    >>> my_filter(lambda x: x > 0, [-1, 3, -2, 5])
    [3, 5]
    >>> my_filter(lambda x: False, [1, 2])
    []
    """
    def g(ys, x):
        if f(x):
            ys.append(x)
        return ys
    
    return reduce(g, xs, [])


def my_zip(*iters):
    """
    Given one or more iterables of the same length, return a list of lists of them
    "zipped" together, ie grouped by index

    itersEachLen = ()
    for item in iters:
        itersEachLen = itersEachLen + (len(item),)
    
    minLen = min(itersEachLen)

    zipped = [[] for _ in range(minLen)]
    
    for it in iters:
        for j, x in enumerate(it):
            if j < minLen:
                zipped[j].append(x)
            else:
                break
    return zipped

    >>> my_zip('abc', 'def', (1, 2, 3))
    [['a', 'd', 1], ['b', 'e', 2], ['c', 'f', 3]]
    >>> my_zip('abcde', 'fg', (1, 2, 3))
    [['a', 'f', 1], ['b', 'g', 2]]
	"""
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
