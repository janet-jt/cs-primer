def filter_recursive(f, xs):
    if len(xs) == 0:
        return []
    
    out = [xs[0]] if f(xs[0]) else []
    xs.pop(0)

    return out + filter_recursive(f, xs)

print(filter_recursive(lambda x: x > 0, [-1, 3, -2, 5]))