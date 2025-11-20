def reduce(f, xs, init=None):

    if init is None:
        out = xs[0]
        xs = xs[1:]
    else:
        out = init
        
    def recursive(out, xs):
        if len(xs) == 0:
            return out
        else:
            out = f(out, xs[0])
            xs.pop(0)
        return recursive(out, xs)
    
    return recursive(out, xs)

print(reduce(lambda acc, x: acc + x, [1, 2, 3, 4]))

def mirror(d, x):
    d[x] = x
    return d

print(reduce(mirror, ['foo', 'bar'], {}))