def pretty(xs, indent=0, depth=1, init=0):

    if len(xs) == 0:
        return []

    x = xs[0]

    if isinstance(x, (list)):
        if len(x) == 0:
            if depth == 1:
                print(f'{" " * indent}[]]')
            else:
                print(f'{" " * indent}[],')
            return []
        elif len(x) == 1:
            print(f'{" " * indent}[{" " * (init-1)}{repr(x[0])}],')
        else:
            print(f'{" " * indent}[{" " * ((init)-1)}{repr(x[0])}')
            pretty(x[1:], indent+init, depth+1, init)
    else:
        if len(xs) == 1:
            if depth == 1:
                print(f'{" " * indent}{repr(x)}]')
            else:
                print(f'{" " * indent}{repr(x)}],')
        else:
            if init == 0 and depth == 1:
                print(f'[{" " * (indent-1)}{repr(x)},')
                init = indent
            else:
                print(f'{" " * indent}{repr(x)},')
    
    return pretty(xs[1:], indent, depth, init)

l = [1, 2, 3, ['a', 'b', ['c'], "foo"], 4]
l2 = [1, 2, 3, ['a', 'b', ['c', 'd', ['e']], "foo"], 4]
l3 = [1, 2, 3, ['a', 'b', ['c', 'd', ['e']], "foo"], 4, []]
l4 = [1, ['a', 'b', 'c', ['foo', 'bar']], 2, 3, []]

pretty(l, 4)
pretty(l2, 4)
pretty(l3, 4)
pretty(l4, 4)