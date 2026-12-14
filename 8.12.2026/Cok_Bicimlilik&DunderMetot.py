import math
class Vektor2D:
    def __init__(self,x,y):
        self.x=x
        self.y=y

    def __add__(self, other):
        if not isinstance(other,Vektor2D):
            return NotImplemented
        return Vektor2D(self.x+self.x,self.y,self.y)

    def __eq__(self, value):
        if not isinstance(self, Vektor2D):
            return NotImplemented
        return self.x == value.x and self.y == value.y

    def __abs__(self):
        return math.sqrt(self.x**2 + self.y**2)

    def __str__(self):
        return f"x:{self.__add__}"