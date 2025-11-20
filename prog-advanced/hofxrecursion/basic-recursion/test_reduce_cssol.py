def reduce(f, xs, init=None):
    def inner(f, xs, acc):
        if len(xs) == 0:
            return acc
        # inner(f, xs[1:], f(acc, xs[0]))
        return inner(f, xs[1:], f(acc, xs[0]))

    if init is None:
        return inner(f, xs[1:], xs[0])
        
    return inner(f, xs, init)

print(reduce(lambda acc, x: acc + x, [1, 2, 3, 4]))