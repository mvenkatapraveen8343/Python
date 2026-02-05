#Animal Sound Simulation
'''
class Animal:

    def speak(self):
        return "Sound"

class Dog(Animal):

    def speak(self):
        return "Bark"

class Cat(Animal):

    def speak(self):
        return "Meow"

dog = Dog()
cat = Cat()

print(dog.speak())
print(cat.speak())
'''
#Bank Account Interest Calculation
'''
class Account:

    def interest_rate(self):
        return 4.0

class SavingsAccount(Account):

    def interest_rate(self):
        return 6.5

class CurrentAccount(Account):

    def interest_rate(self):
        return 3.0

sa = SavingsAccount()
ca = CurrentAccount()

print(sa.interest_rate())
print(ca.interest_rate())
'''
#Role Description in an Institution
'''
class Person:

    def role(self):
        return "General Person"

class Teacher(Person):

    def role(self):
        return "Teaches Students"

class Student(Person):

    def role(self):
        return "Learn Subjects"

teacher = Teacher()
student = Student()

print(teacher.role())
print(student.role())
'''
#Vehicle Speed Reporting
'''
class Vehicle:

    def max_speed(self):
        return "100KM/H"

class Bike(Vehicle):

    def max_speed(self):
        return "80KM/H"

class Car(Vehicle):

    def max_speed(self):
        return "180KM/H"

bike = Bike()
car = Car()

print(bike.max_speed())
print(car.max_speed())
'''
#Shape Area Calculation

class Shape:

    def area(self):
         return 0

class Triangle(Shape):
    
    def __init__(self,base,height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height

class Circle(Shape):

    def __init__(self,radius):
        self.radius = radius

    def area(self):
        return 3.14*self.radius**2

class Rectangle(Shape):

    def __init__(self,length,width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

base = int(input("Enter the Base of the Triangle : "))
height = int(input("Enter the Height of the Triangle : "))
triangle = Triangle(base,height)
print("Area of the Triangle :",triangle.area())

radius = int(input("Enter the Radius : "))
circle = Circle(radius)
print("Area of the Circle :",circle.area())

length = int(input("Enter the Length : "))
width = int(input("Enter the Width : "))
rectangle = Rectangle(length,width)
print("Area of the Rectangle :",rectangle.area())
