class Vec:
    def __init__(self, *num):
        self.num = num
    
    def __add__(self, other):
        if len(self.num) == len(other.num):
            return Vec(*(num1 + num2 for num1, num2 in zip(self.num, other.num)))
        
        if len(self.num) < len(other.num):
            self.num, other.num = other.num, self.num
            
        for _ in range(len(self.num)-len(other.num)):
            other.num += (0,)
        
        return Vec(*(num1 + num2 for num1, num2 in zip(self.num, other.num)))

    def __sub__(self, other):
        if len(self.num) == len(other.num):
            return Vec(*(num1 - num2 for num1, num2 in zip(self.num, other.num)))
        
        if len(self.num) < len(other.num):
            for _ in range(len(other.num)-len(self.num)):
                other.num += (0,)

        if len(self.num) > len(other.num):
            for _ in range(len(self.num)-len(other.num)):
                other.num += (0,)
                
        return Vec(*(num1 - num2 for num1, num2 in zip(self.num, other.num)))
    
    def __mul__(self, other):
        if type(other) is int:
            return Vec(*list(map(lambda n: n * other, self.num)))
        else:
            return Vec(*(num1 * num2 for num1, num2 in zip(self.num, other.num)))
        
    def __eq__(self, other):
        return self.num == other.num

    def __repr__(self):
        return f'Vec{self.num}'

if __name__ == '__main__':
    v1 = Vec(3,2)
    v2 = Vec(1,2)
    v3 = Vec(2, 3, 4)
    v4 = Vec(5, 6, 7, 8 ,9)
    v5 = Vec(3,2)

    print(v1 + v2)
    print(v3 + v4)
    print(v1 - v2)
    print(v2 - v1)
    print(v3 - v4)
    print(v4 - v3)
    print(v1 * 2)
    # print(2 * v1)
    print(v1 * v2)
    print(v1 * 2 * v2)
    print(v1 == v2)
    print(v1 == v5)