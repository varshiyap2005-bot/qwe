from math import pi
print("\t\t POLYMORPHIDM \n")
class Shape:
    def __init__(self,name):
        self.name=name
    def area(self):
        pass
    def __str__(self):
        return self.name

class Square(Shape):
    def __init__(self,length):
        super().__init__("Square")
        self.length=length
    def area(self):
        return self.length**2
    def fact(self):
        return"All sides are equal"

class Circle(Shape):
    def __init__(self,radius):
        super().__init__("Circle")
        self.radius=radius
    def area(self):
        return pi*self.radius**2
    def fact(self):
        return"circle has no sides"

a=Square(5)
b=Circle(7)
print(a)
print(a.fact())
print("Area:",a.area())
print(b)
print(b.fact())
print("Area:",b.area())

         
