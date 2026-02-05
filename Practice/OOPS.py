#Design a Bank Account Class
'''
Create a class BankAccount with the following features:

deposit(amount)

withdraw(amount)

check_balance()

Private attribute for balance

Concepts Tested: Encapsulation, methods, data hiding (__balance), accessors.
'''
'''
class BankAccount:
    
    def __init__(self, name, account_no, balance):

        self.name = name
        self.account_no = account_no
        self.__balance = balance

    def deposit(self,amount):

        if amount > 0:
            self.__balance += amount
            print(f"Successfully {amount} deposited")

        else:
            print("Invalid Amount")

    def withdraw(self,amount):

        if amount > 0:
            if amount <= self.__balance:
                self.__balance -= amount
                print(f"Successfully {amount} withdrawn")

            else:
                print("Insufficient Balance")

        else:
            print("Invalid Amount")

    def check_balance(self):

        print(f"Your Account Balance : {self.__balance}")

name = input("Enter the Name : ")
account_no = int(input("Enter the Account Number : "))
balance = float(input("Enter the Balance : "))

bank = BankAccount(name, account_no, balance)

amount = int(input("Enter the Deposit Amount : "))
bank.deposit(amount)

amount = int(input("Enter the Withdrawn Amount : "))
bank.withdraw(amount)

bank.check_balance()
'''
#Implement an Inheritance Hierarchy (Vehicle Example)
'''
Create a base class Vehicle with common attributes like make, model, and year.

Then create subclasses:

Car with an extra seats attribute

Bike with an extra engine_capacity attribute

Add a method display_info() in each class.

Concepts Tested: Inheritance, method overriding, use of super().
'''
'''
class Vehicle:

    def __init__(self, brand, model, year):

        self.brand = brand
        self.model = model
        self.year = year

    def display_info(self):

        print(f"Brand : {self.brand}")
        print(f"Model : {self.model}")
        print(f"Year : {self.year}")

class Car(Vehicle):

    def __init__(self, brand, model, year, seats):

        super().__init__(brand, model, year)
        self.seats = seats

    def display_info(self):

        super().display_info()
        print(f"Seats : {self.seats}")

class Bike(Vehicle):

    def __init__(self, brand, model, year, engine_capacity):

        super().__init__(brand, model, year)
        self.engine_capacity = engine_capacity

    def display_info(self):

        super().display_info()
        print(f"Engine Capacity : {self.engine_capacity}")

brand = input("Enter the Brand Name : ")
model = input("Enter the Model Name : ")
year = int(input("Enter the Year : "))
seats = int(input("Enter the Seats : "))

car = Car(brand, model, year, seats)
car.display_info()

brand = input("Enter the Brand Name : ")
model = input("Enter the Model Name : ")
year = int(input("Enter the Year : "))
engine_capacity = input("Enter the Engine Capacity : ")

bike = Bike(brand, model, year, engine_capacity)

bike.display_info()
'''
#Shape Area Calculation
'''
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
        return 3.14 * self.radius ** 2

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
'''
#Bank Account System
'''
class BankAccount:

    def __init__(self, account_holder, balance):

        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):

        if amount > 0:

            self.balance += amount

            print(f"Successfully Deposited : {amount}")

        else:

            print("Invalid Amount")

    def withdraw(self, amount):

        if amount <= self.balance:

            self.balance -= amount

            print(f"{amount} Successfully Withdrawn")

        elif amount > self.balance:

            print("Insufficient Balance")

        else:

            print("Invalid Amount")

    def check_balance(self):

        print(f"Your Remaining Balance : {self.balance}")

account_holder = input("Enter Your Name : ")
balance = float(input("Enter the Balance : "))

bank = BankAccount(account_holder, balance)

amount = float(input("Enter the Deposit Amount : "))
bank.deposit(amount)

amount = float(input("Enter the Withdrawn Amount : "))
bank.withdraw(amount)

bank.check_balance()
'''
#Student Grade Calculator
'''
class Student:

    def __init__(self, name, roll_no, marks):

        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def average(self, average_marks):

        average_marks = self.marks/3
        print(f"Average Marks : {average_marks}")

    def grade(self):

        if average_marks >= 90:
            return "Grade A"

        elif average_marks >= 75:
            return "Grade B"

        elif average_marks >= 60:
            return "Grade C"

        elif average_marks >= 35:
            return "Grade D"

        else:
            return "Fail"

name = input("Enter Your Name : ")
roll_no = int(input("Enter Your Roll No : "))
marks = list(map(int,input("Enter Your Marks in 3 Subjects [A, B, C] : ").split(",")))

student = Student(name, roll_no, marks)

student.average(average_marks)
print(student.grade())
'''
