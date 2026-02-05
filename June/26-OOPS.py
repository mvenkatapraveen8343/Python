#Procedural Programming
'''
    It is a programming style where the program logic is divided into functions and data is passed to them.

    Data is globally accessible and can be modified.

    Real world objects cannot be represented as a single entity using this language.
'''
#OOPS - Object Oriented Programming
'''
    This style of programming  is built on objects.

    An object consists of attributes(properties) and methods(functions/actions/operations associated
    with the object) bundled together.

    We use classes to bundle them together.

    Class is a blueprint or template that is used to write the attributes and methods of an object together
'''
#Object
'''
    Created using the class by passing actual values
    
    It is also called as Instance
    
    It should be created outside the class
'''
#How to assign attributes to Objects?
'''
    It is done using a special method called __init__

    We also call that as constructor

    Self should be given as first parameter to the constructor
    
    It will be automatically called when we are creating objects of the classes
'''
#Usage of Self
'''
    Self refers to the object on which a certain function is called

    We dont have to pass any argument to self while making function calls,
    it will be automatically passed.
'''
#Accessing Properties and Calling Functions
'''
    Inside the class, it is eitherself.attribute_name or self.fun_name()
'''
'''
class pen:
    
    #Assigning Properties __init__
    
    def __init__(self,brand,ink,level,model):
        self.pen_brand = brand
        self.pen_ink = ink
        self.pen_level = level
        self.pen_model = model

    def write(self):
        if self.pen_level > 0:
            print("You can write with this Pen")

        else:
            print("You cannot write with this Pen")

parker_pen = pen("Parker", "Blue", 50, "Ball Point")

#Object.Attribute
print(parker_pen.pen_ink)

#Object.fun_name
parker_pen.write()

reynolds_pen = pen("Reynolds", "Black", 80, "Ball Point")

print(reynolds_pen.pen_brand)

#

class clothes:
    def __init__(self, brand, colour, size, model):
        self.clothes_brand = brand
        self.clothes_colour = colour
        self.clothes_size = size
        self.clothes_model = model

    def write(self):
        if self.clothes_size == "Medium":
            print("You can wear it.")
        else:
            print("You cannot wear it.")

trends_clothes = clothes("Zudio", "Navy Blue", "Medium", "Formal")
print(trends_clothes.clothes_size)

trends_clothes.write()

#

class student_details:

    def __init__(self, name, batch, id_no, roll_no):

        self.student_name = name
        self.student_batch = batch
        self.student_id_no = id_no
        self.student_roll_no = roll_no

    def display(self):
        print(self.student_name)
        print(self.student_batch)
        print(self.student_id_no)
        print(self.student_roll_no)

student_1 = student_details("Praveen", "PFS-25", "CDH0075", 20)

print(student_1.student_name)

student_1.display()
'''
#Create a Car object and demonstrate the use of all methods.
'''
class car:

    def __init__(self, brand, color, model, mileage):
        self.car_brand = brand
        self.car_color = color
        self.car_model = model    
        self.car_mileage = mileage

    def display_info(self):
        print(self.car_brand)
        print(self.car_color)
        print(self.car_model)
        print(self.car_mileage)
        

    def update_mileage(self, new_miles):
        if new_miles > self.car_mileage:
            self.car_mileage = new_miles
            print(f"Mileage updated to {self.car_mileage} km/l")
        else:
            print("Mileage is not Updated.")

    def age(self, current_year):
        return current_year - self.car_model

benz_car = Car("Benz", "Black", 2025, 20)

benz_car.display_info()
benz_car.update_mileage(22)
print("Car Color:", benz_car.car_color)
print("Car Age in 2030:", benz_car.age(2030))
'''
#Create a student object, calculate the average marks, and display all details.
'''
class student:

    def __init__(self, name ,id_num, batch, marks):

        self.student_name = name
        self.student_id = id_num
        self.student_batch = batch
        self.student_marks = marks

    def display(self):
        print(self.student_name)
        print(self.student_id)
        print(self.student_batch)
        print(self.student_marks)
        
    def avg_marks(self):
        return sum(self.student_marks)/len(self.student_marks)
        
student1 = student("Praveen","CDH0075","PFS25",[75,50,35,40,55,80])
student1.display()
print(student1.avg_marks())
'''
#Create rectangle objects and demonstrate each method.
'''
class rectangle:

    def __init__ (self, length, width):

        self.length = length
        self.width = width

    def display(self):
        print(self.length)
        print(self.width)

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2*(self.length + self.width)

    def is_square(self):
        if self.length == self.width:
            return True
        else:
            return False

box = rectangle(10,5)
box.display()
print(box.area())
print(box.perimeter())
print(box.is_square())
'''
#Create a bank account object, perform some deposits and withdrawals and
#display balance after each transaction.
'''
class bank_account:

    def __init__(self, account_no, account_holder, balance):

        self.account_no = account_no
        self.account_holder = account_holder
        self.balance = balance

    def display(self):

        print("Account Number :",self.account_no)
        print("Account Holder Name :",self.account_holder)
        print("Account Balance :",self.balance)

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposited Amount :",amount)
        else:
            print("Invalid Amount")
        self.display_balance()

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid Amount")
        elif amount <= self.balance:
            self.balance -= amount
            print("Withdrawn Amount :",amount)
        else:
            print("Insufficient Balance")
        self.display_balance()

    def display_balance(self):
        print("Remaining Balance : ",self.balance)

bank = bank_account("38583658431", "Mahamkali Venkata Praveen", 57842.64)
bank.display()
bank.deposit(250.580)
bank.withdraw(1000)
'''
#Create employee objects, give raises, and display updated information
'''
class employee:

    def _init_(self,emp_id,name,position,salary):

        self.emp_id = emp_id
        self.name = name
        self.position = position
        self.salary = salary

    def display(self):

        print(f"Emp_id: {self.emp_id}")
        print(f"Emp_name: {self.name}")
        print(f"Emp_position: {self.position}")
        print(f"Emp_salary: {self.salary}")

    def give_raise(self,amount):
        self.salary += amount

        

Emp1 = employee(69,"Pradeep","CEO",999999)
Emp2 = employee(96,"Praveen","CTO",666666)
Emp1.give_raise(5000)
Emp2.give_raise(6000)
Emp1.display()
Emp2.display()
'''
#Create a book object, apply discount, and display the updated info.
'''
class book:

    def _init_(self,title,author,publisher,price):

        self.title = title
        self.author = author
        self.publisher = publisher
        self.price = price

    def display(self):

        print(f"Title : {self.title}")
        print(f"Auhtor : {self.author}")
        print(f"Publisher : {self.publisher}")
        print(f"Price : {self.price}")

    def discount(self,disc_per):
        disc_amt = (disc_per/100)*self.price
        self.price -= disc_amt
        
book1 =book("The Power of Habit", "Charles Duhigg", "Random House", 499.00)
book1.display()
book1.discount(15)
book1.display()
'''
# Create a circle object, print its area and circumference, change the radius, and print updated values.
'''
import math
class circle:

    def _init_(self,radius):
        self.radius = radius

    def area(self):
        return math.pi*(self.radius**2)
    def circumference(self):
        return 2*math.pi*self.radius
    def update_radius(self,new_radius):
        self.radius = new_radius

circle1=circle(5)
print(circle1.area())
print(circle1.circumference())

circle1.update_radius(7)
print(circle1.area())
print(circle1.circumference())
'''            
#Create a movie object, add and remove actors, and display details.
'''
class Movie:
    def _init_(self, title, director, year):
        self.title = title
        self.director = director
        self.year = year
        self.actors = []

    def add_actor(self, actor_name):
        self.actors.append(actor_name)

    def remove_actor(self, actor_name):
        if actor_name in self.actors:
            self.actors.remove(actor_name)
        else:
            print(f"{actor_name} is not in the actors list.")

    def display_movie(self):
        print(f"Title: {self.title}")
        print(f"Director: {self.director}")
        print(f"Year: {self.year}")
        print("Actors:")
        for actor in self.actors:
            print(f" - {actor}")
movie1 = Movie("kannappa", "Manchu Vishnu", 2025)
movie1.add_actor("Prabhas")
movie1.add_actor("Mohanlal")
movie1.add_actor("Akshay Kumar")

movie1.remove_actor("Tom Hardy")  # Not in the list
movie1.remove_actor("Mohanlal")

movie1.display_movie()
'''
#Create a laptop object, upgrade RAM, apply discount, and display specs before and after changes.
'''
class Laptop:
    def _init_(self, brand, model, processor, ram, price):
        self.brand = brand
        self.model = model
        self.processor = processor
        self.ram = ram  
        self.price = price

    def upgrade_ram(self, additional_ram):
        self.ram += additional_ram

    def apply_discount(self, discount_percentage):
        discount = (discount_percentage / 100) * self.price
        self.price -= discount

    def display_specs(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Processor: {self.processor}")
        print(f"RAM: {self.ram} GB")
        print(f"Price: ₹{self.price:.2f}")
        
laptop1 = Laptop("HP", "Pavilion", "Intel i5", 8, 60000.00)

print("Before changes:")
laptop1.display_specs()

laptop1.upgrade_ram(8)
laptop1.apply_discount(10)

print("\nAfter changes:")
laptop1.display_specs()
'''
