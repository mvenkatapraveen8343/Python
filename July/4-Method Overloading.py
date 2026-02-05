#2.Method Overloading
'''
    In class there exist multiple methods with the same name with difference in
    no. of parameters and data types, we call that as Method Overloading.

    Python does not support native method loading.

    We can stimulate it using variable length arguments and default arguments in method definitions.
'''
'''
class Calculator:

    def add(self,*args):

        sum_numbers = sum(args)
        print(sum_numbers)

cal_1 = Calculator()
cal_1.add(52,84)
cal_2 = Calculator()
cal_2.add(52,84,76,49)
'''
#Shapes
'''
class Shape:

    def __init__(self,name):
        self.name = name

    def area(self,*args):

        if self.name == "Circle":
            
            r = args[0]
            area = 3.14 * r ** 2
            print(area)

        if self.name == "Square":
            
            a = args[0]
            area = a * a
            print(area)

        if self.name == "Triangle":
            
            b = args[0]
            h = args[1]
            area = 0.5 * b * h
            print(area)
        
circle = Shape("Circle")
circle.area(15)

square = Shape("Square")
square.area(10)

triangle = Shape("Triangle")
triangle.area(10,15)
'''
'''
class Person:

    def __init__(self, name):
        self.name = name

    def __str__(self):
        return self.name

    def __len__(self):
        return len(self.name)

name = Person("Mahamkali Venkata Praveen")
print(name)
print(len(name))
'''
class Coordinate:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x},{self.y})"

    def __len__(self):
        return 2

    def __add__(self,other):

        resultant = (self.x + other.x, self.y + other.y)
        return resultant

point_1 = Coordinate(10,5)
print(point_1)
print(len(point_1))

point_2 = Coordinate(15,10)
print(point_2)
print(len(point_2))

print(point_1 + point_2)
