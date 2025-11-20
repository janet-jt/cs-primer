class Vec:
    def __init__(self, *num):
        self.num = num

    def __repr__(self):
        return f'Vec{self.num}'
    
    def __add__(self, other):
        return Vec(*(num1 + num2 for num1, num2 in zip(self.num, other.num)))

    def __sub__(self, other):
        return Vec(*(num1 - num2 for num1, num2 in zip(self.num, other.num)))
    
    def __mul__(self, other):
        if type(other) is int:
            return Vec(*list(map(lambda n: n * other, self.num)))
        else:
            return Vec(*(num1 * num2 for num1, num2 in zip(self.num, other.num)))
        
    def __eq__(self, other):
        return self.num == other.num
    
    def magnitude(self):
        sum = 0
        for x in self.num:
            sum = sum + x**2
        return sum**0.5

if __name__ == '__main__':
    v1 = Vec(3,2)
    v2 = Vec(1,2)
    v3 = Vec(3, 4)
    
    assert v1 + v2 == Vec(4, 4)
    assert v1 - v2 == Vec(2, 0)
    assert v1 * 2 == Vec(6, 4)
    assert v1 * v2 == Vec(3, 4)
    assert v1 * 2 * v2 == Vec(6, 8)
    assert v3.magnitude() == 5.0
    print('ok')
