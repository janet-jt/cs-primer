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
    if init == None:
        for i, x in enumerate(xs):
            if i == 0:
                singleVal = x
            else:
                singleVal = f(singleVal, x)
    else:
        singleVal = init
        for x in xs:
            singleVal = f(singleVal, x)
    
    return singleVal

def product(nums):
    """
    Return the product of the given numbers

    >>> product([2, 3])
    6
    >>> product([-1.0, -1.0, -1.0])
    -1.0
    >>> product([])
    1
    """
    productNum = 1
    for n in nums:
        productNum = n * productNum
    return(productNum)


def my_map(f, xs):
    """
    Return a new list, with the function f applied to each item in the given list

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
    newList = []
    for x in xs:
        newList.append(f(x))
    return newList

def my_filter(f, xs):
    """
    Given a predicate function f (a function which returns True or False) and a list
    xs, return a new list with only the items of xs where f(x) is True

    >>> my_filter(lambda x: x > 0, [-1, 3, -2, 5])
    [3, 5]
    >>> my_filter(lambda x: False, [1, 2])
    []
    """
    newList = []
    for x in xs:
        if f(x):
            newList.append(x)
    return newList


def my_zip(*iters):
    """
    Given one or more iterables of the same length, return a list of lists of them
    "zipped" together, ie grouped by index

    >>> my_zip('abc', 'def', (1, 2, 3))
    [['a', 'd', 1], ['b', 'e', 2], ['c', 'f', 3]]
    >>> my_zip('abcde', 'fg', (1, 2, 3))
    [['a', 'f', 1], ['b', 'g', 2]]
	"""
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