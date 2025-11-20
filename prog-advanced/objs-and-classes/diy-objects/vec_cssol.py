from collections import namedtuple

Vec = namedtuple('Vec', ('x', 'y'))

def vec_str(v1):
    return f'<{v1.x}, {v1.y}>'

def magnitude(v1):
    return (v1.x**2 + v1.y**2)**0.5

def vec_mul(v1, s):
    return Vec(s * v1.x, s * v1.y)

def vec_equals(v1, v2):
    return v1.x == v2.x and v1.y == v2.y

def vec_add(v1, v2):
    return Vec(v1.x + v2.x, v1.y + v2.y)

def vec_sub(v1, v2):
    return Vec(v1.x - v2.x, v1.y - v2.y)

def vec_neg(v1):
    return Vec(-v1.x, -v1.y)


if __name__ == '__main__':
    v1 = Vec(3, 2)
    v2 = Vec(1, 1)
    v3 = Vec(3, 4)

    assert magnitude(v2) == 2**0.5
    assert magnitude(v3) == 5
    assert vec_equals(vec_mul(v1, 2), Vec(6, 4))
    assert vec_equals(vec_add(v1, v2), Vec(4, 3))
    assert vec_equals(vec_sub(v1, v2), Vec(2, 1))
    assert vec_equals(vec_neg(v1), Vec(-3, -2))

    print(vec_str(v1))
    print('ok')
