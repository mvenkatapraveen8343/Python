#Topic - 1A Python Basics – Syntax, Variables, and Data Types
'''
age = 21
print("My Age : ", age)

name = input("Enter your name : ")
age = int(input("Enter your age : "))
print("Hello", name, "you are", age, "years old!")

a = 10.254
print(int(a))

a = "45"
b = 45
c = 45.0
d = True

print(type(a))
print(type(b))
print(type(c))
print(type(d))
'''
#Topic - 1B
'''
a = 15
b = 30

print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a%b)
print(a**b)

a = int(input("Enter A : "))
b = int(input("Enter B : "))

print(a==b)
print(a!=b)
print(a<b)
print(a>b)
print(a<=b)
print(a>=b)

a = 10
b = 20
c = 30
print(a < b and b < c)
print(a > b and b > c)
print(not(a==10))

x = 5
print(x)

x += 10
print(x)

x -= 10
print(x)

x *= 10
print(x)

x /= 10
print(x)

x //= 10
print(x)

x %= 10
print(x)

x **= 10
print(x)
'''
#Topic 2: Control Flow – if, elif, else

#Task 1: Even or Odd
'''
a = int(input("Enter a number : "))

if a % 2 == 0:
    print("Even")

else:
    print("Odd")

#Task 2: Grading System

marks = int(input("Enter your marks : "))

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
elif marks >= 40:
    print("Grade D")
else:
    print("Fail")

#Task 3: Age Category 

age = int(input("Enter your age : "))

if age <= 13:
    print("Child")
elif age <= 19:
    print("Teen")
elif age <= 60:
    print("Adult")
elif age > 60:
    print("Senior")
else:
    print("Invalid Age")

#Task 4: Max of 3 Numbers

a,b,c = list(map(int,input("Enter A,B,C : ").split(",")))

if a >= b and a >= c:
    print("Largest Number is A")
elif b >= a and b >= c:
    print("Largest Number is B")
else:
    print("Largest Number is C")

#Task 5: Check if a year is a leap year

year = int(input("Enter a year : "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("Leap Year")
else:
    print("Not a Leap Year")
'''
#Topic 3: Loops in Python

#Task 1: Print 1 to 10 using a for loop
'''
for i in range(1,11):
    print(i)

#Task 2: Print even numbers from 1 to 20 using a while loop

num = 20
i = 1

while i <= num:
    if i % 2 == 0:
        print(i)
    i += 1

#Task 3: Sum of numbers from 1 to 100 using a loop

sum = 0
for i in range(1, 101):
    sum += i
print(sum)

#Task 4: Ask user to enter numbers until they type 0. Then print the sum

a = int(input("Enter a number : "))
sum = 0

while a != 0:
    sum += a
    print(sum)
    a = int(input("Enter a number : "))

#Task 5: Print multiplication table for a number (e.g. 7 × 1 to 10)

num = int(input("Enter a number : "))

for i in range(1,11):
    print(num, "X", i, " =", num*i)

#Task 6: Prime Number Check

num = int(input("Enter a number : "))

if num < 2:
    print("Not a Prime Number")

else:
    for i in range(2, int(num**0.5)+1):
        if num % i== 0:
            print("Not a Prime Number")
            break

    else:
        print("Prime Number")
'''
#Topic 4: Data Structures in Python

#1.Strings
'''
name = "My Name is Mahamkali Venkata Praveen"
me = ["My","Name","is","Praveen"]

print(name.upper())
print(name.lower())
print(name.capitalize())
print(name.title())
print(name.strip())
print(name.replace("Mahamkali Venkata Praveen", "MAHAMKALI VENKATA PRAVEEN"))
print(name.find("is"))
print(name.count("a"))
print(name.split())
print(' '.join(me))

#Task 1: Strings

name = input("Enter a Name : ")

print(len(name))
print(name[0],name[-1])
print(name.upper())

if "a" in name:
    print(name)
    
vowels = "aeiouAEIOU"
new_name = ""
for char in name:
    if char in vowels:
        new_name += "*"
    else:
        new_name += char

print(new_name)
'''
#2. Lists
'''
fruits = ["Apple","Mango","Banana","Orange","Grapes"]
numbers = [1,2,3,4,5,6,7,8]

fruits.append("Guava")
print(fruits)

fruits.insert(3,"Strawberry")
print(fruits)

fruits.remove("Mango")
print(fruits)

fruits.pop(5)
print(fruits)

fruits.sort()
print(fruits)

fruits.reverse()
print(fruits)

print(fruits.count("Apple"))

print(fruits.index("Grapes"))

new_list = fruits.copy()
print(new_list)

fruits.clear()
print(fruits)

#Task 2: Lists

fruits = ["Apple","Mango","Banana","Orange","Grapes"]

fruits.insert(2,"Guava")
print(fruits)

fruits.append("Strawberry")
print(fruits)

fruits.pop(0)
print(fruits)

fruits.sort()
print(fruits)

print(len(fruits))
'''
#3. Tuples
'''
num = (1,1,2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9)

print(num.count(2))
print(num.index(7))

#Task 3: Tuples

num = (1,2,2,3,3,3,4,4,4,4)

print(num[0],num[-1])
print(set(num))
print(list(num))
print(min(num))
print(max(num))
print(num.count(2))
'''
#4. Sets
'''
num = {1,2,2,3,3,3,4,4,4,4,5,5,5,5,5}
digits = {1,2,3,4,5,6,7,8,9}

num.add(6)
print(num)

num.remove(6)
print(num)

num.discard(5)
print(num)

num.pop()
print(num)

print(digits.union(num))

print(num & digits)

print(digits - num)

num.clear()
print(num)

#Task 4: Sets

num1 = {1, 2, 2, 3, 4}
num2 = {3, 5, 6}

num1.add(6)
print(num1)

num1.remove(2)
print(num1)

print(num1 & num2)

print(num2.union({7,8}))
'''
#5. Dictionaries
'''
person = {"name": "Praveen", "age": 21}

print(person.get("age"))
print(person.keys())
print(person.values())
print(person.items())

person.update({"age": 30})
print(person)

print(person.pop("age"))
print(person)

#Task 5: Dictionaries

details = {"name": "Praveen",
           "age": 21,
           "city": "Hyderabad"}
print(details)

details.update({"age": 30})
print(details)

details.update({"profession": "student"})
print(details)

print(details.keys())
print(details.values())

details.setdefault("email","Not available")
print(details.get("email"))
'''
#Topic 6: Functions in Python
'''
#Task 1: Greet User

def greet(name):
    print(f"Hello, {name}!")

greet("Praveen")

#Task 2: Calculate Square

def square(num):
    return num * num

print(square(100))

#Task 3: Check Even or Odd

def even_odd(num):
    if num % 2 == 0:
        return "Even"
    return "Odd"

print(even_odd(200))

#Task 4: Sum of N Numbers

def sum_num(n):
    sum = 0
    for i in range(1,n+1):
        sum += i
    return sum

print(sum_num(100))

#Function Parameters and Return Values

#1. Positional & Default Arguments

def greet(name, msg = "Good Morning!"):
    print(f"Hello {name} {msg}")

greet("Praveen")
greet("Praveen", "Good Night!")

#2. Keyword Arguments

def student_info(name, age, branch):
    print(f"Name : {name}, Age : {age}, Branch : {branch}")

student_info("Praveen", 21, "ECE")

#3. Variable-Length Arguments (*args and **kwargs)

#*args: Accepts multiple positional arguments as a tuple

def total(*num):
    return sum(num)

print(total(10, 20, 30, 40, 50))

#**kwargs: Accepts multiple keyword arguments as a dictionary

def info(**data):
    for key, value in data.items():
        print(f"{key}: {value}")

info(Name = "Praveen", Age = 21, Course = "Python", City = "Hyderabad")

#4. Return Multiple Values

def calculate(a,b):
    return a+b, a-b, a*b, a/b, a//b, a%b, a**b

print(calculate(10,5))

#Task 1: Greeting with default value

def welcome(name = "Guest"):
    print(f"Hello {name}")

welcome()
welcome("Praveen")

#Task 2: Total of any number of inputs

def total_sum(*num):
    return sum(num)

print(total_sum(0,1,2,3,4,5,6,7,8,9))

#Task 3: Print user profile info

def display(**info):
    for k, v in info.items():
        print(f"{k} => {v}")

display(Name = "Praveen", Age = 21)

#Lambda Functions (Anonymous Functions)

#1. Add two numbers

add = lambda a,b: a+b

print(add(10,15))

#2. Square of a number

square = lambda a: a*a

print(square(10))

#3. Check even number

even_num = lambda n: n % 2 == 0

print(even_num(150))

#4. Sort list of tuples by second element

pairs = [(1,2),(3,4),(5,6),(7,8),(9,10)]
pairs.sort(key = lambda x: x[1])

print(pairs)

#Task 1: Lambda to get cube of number

cube = lambda x: x**3

print(cube(3))

#Task 2: Lambda to return max of two numbers

max_num = lambda a,b: a if a > b else b

print(max_num(85, 64))

#Task 3: Use map() with lambda

nums = [1,2,3,4,5,6,7,8,9]
squares = list(map(lambda x: x*x, nums))

print(squares)

#Task 4: Use filter() with lambda

nums = [1,2,3,4,5,6,7,8,9]
even_nums = list(filter(lambda x : x % 2 == 0, nums))

print(even_nums)
'''
#Variable Scope
'''
#Example 1: Local vs Global

x = 10

def show():
    x = 5
    print("Inside :",x)

show()
print("Outside :",x)

#Example 2: Using global

x = 10

def modify():
    global x
    x = 20

modify()
print(x)

#Example 3: nonlocal inside nested functions

def outer():
    x = "Outer"

    def inner():
        nonlocal x
        x = "Inner"

    inner()
    return x

print(outer())
'''
#Loops & Comprehensions

#Part 1: Python Loops Recap

#for loop – iterate over a sequence
'''
for i in range(5):
    print(i)

#while loop – runs until a condition becomes False

count = 0

while count < 5:
    print(count)
    count += 1

#Example with break and continue

for i in range(5):
    if i == 2:
        continue
    if i == 4:
        break
    print(i)

#Example
    
for i in range(3):
    print("Outer", i)
    for j in range(2):
        print("  Inner", j)
'''
#Part 2: Comprehensions
'''
#1. List Comprehension

#Example 1: Square Numbers

nums = [1,2,3,4,5,6,7,8,9]
squares = [x**2 for x in nums]

print(squares)

#Example 2: Filter Even Numbers

nums = [1,2,3,4,5,6,7,8,9]
even = [x for x in nums if x % 2 == 0]

print(even)

#2. Set Comprehension

#Example : Unique Cubes

nums = [1,2,2,3,3,3,4,4,4,4,5,5,5,5,5]
unique_cubes = {x**3 for x in nums}

print(unique_cubes)

#3. Dictionary Comprehension

words = ["Apple","Banana","Orange","Grapes"]
length = {word: len(word) for word in words}

print(length)
'''
#Exception Handling in Python
'''
#Example

try:
    num = int(input("Enter a number: "))
    print(10 / num)
except ZeroDivisionError:
    print("You can't divide by zero!")
except ValueError:
    print("That's not a valid number!")
'''
#Object-Oriented Programming (OOP) in Python
'''
class Student():
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def display(self):
        print(f"Name : {self.name}, Grade : {self.grade}")

student = Student("Praveen", "A")

student.display()
'''
#Inheritance
'''
class Person:

    def __init__(self, name):
        self.name = name

    def greet(self):
        print(f"Hello! Nice to Meeting You {self.name}")

class Teacher(Person):

    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject

    def teach(self):
        print(f"I teach {self.subject}")

person = Person("Praveen")
person.greet()

teacher = Teacher("Praveen","Python")
teacher.teach()
'''
#Encapsulation
'''
#Example: Bank Account

class BankAccount:

    def __init__(self, name, balance):
        self.name  = name
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance  += amount
            print(f"successfully ₹{amount} Deposited.")

    def withdraw(self,amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"Successfully ₹{amount} Withdrawn.")
        else:
            print("Insufficient Balance")

    def show_balance(self):
        print(f"Balance for {self.name} : ₹{self.__balance:.2f}")

bankaccount = BankAccount("Praveen", 12500.00)

bankaccount.deposit(2000)

bankaccount.withdraw(3000)

bankaccount.show_balance()

#Example: StudentRecord

class StudentRecord:
    
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks

    def add_marks(self, marks):
        self.__marks += marks
        print(f"{marks} Marks Added.")

    def show(self):
        print(f"Name : {self.name}, Marks : {self.__marks}")

student = StudentRecord("Praveen", 456)

student.add_marks(44)

student.show()
'''
#Polymorphism
'''
class Dog:

    def sound(self):
        print("Bark")

class Cat:

    def sound(self):
        print("Meow")

def animal_sound(animal):
    animal.sound()

dog = Dog()
animal_sound(dog)

cat = Cat()
animal_sound(cat)

class Bird:

    def fly(self):
        print("Bird flies high.")

class Plane:

    def fly(self):
        print("Plane flies faster.")

def fly_test(obj):
    obj.fly()

bird = Bird()
fly_test(bird)

plane = Plane()
fly_test(plane)
'''
#Task
'''
class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hello Everyone. This is {self.name}")

class Student(Person):

    def __init__(self, name, age, marks):
        super().__init__(name, age)
        self.__marks = marks

    def add_marks(self,marks):
        self.__marks += marks

    def introduce(self):
        print(f"Hello Everyone. This is {self.name} with {self.__marks} Marks.")

class Teacher(Person):

    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.__subject = subject

    def set_subject(self, subject):
        self.__subject = subject

    def introduce(self):
        print(f"Hello Everyone. This is {self.name} for {self.__subject} subject")

def show_introduction(person):
    person.introduce()

PERSON = Person("Praveen", 21)
show_introduction(PERSON)

STUDENT = Student("Praveen", 21, 881)
show_introduction(STUDENT)

TEACHER = Teacher("Pradeep", 25, "Python")
show_introduction(TEACHER)
'''
#Decorators in Classes
'''
#1. @staticmethod

class Math:
    @staticmethod
    def add(a,b):
        return a+b

print(Math.add(10,5))

#2. @classmethod

class Student:
    college_name = "Amrita Sai"

    @classmethod
    def change_college(cls,name):
        cls.college_name = name

Student.change_college("Codegnan")
print(Student.college_name)

#3. @property

class Circle:

    def __init__(self,radius):
        self.__radius = radius

    @property
    def area(self):
        return 3.14 * self.__radius**2

circle = Circle(10.2)
print(circle.area)

#Task

class Calculator:
    creator_name = "Praveen"

    @staticmethod
    def multiply(a,b):
        return a * b

    @classmethod
    def set_creator(cls,name):
        cls.creator_name = name
        return cls.creator_name

    @property
    def version(self):
        return "Calc v1.0"

print(Calculator.multiply(5,10))

print(Calculator.set_creator("Venkata Praveen"))

print(Calculator().version)
'''
#Built-in Functional Tools in Python
'''
#Tasks

#Map

nums = [2,4,6,8,10]
double = list(map(lambda x: x+x, nums))

print(double)

#Filter

nums = [30,60,45,80,10]
pick = list(filter(lambda x: x > 50, nums))

print(pick)

#Zip

names = ['Praveen', 'Ravi']
marks = [88, 75]
combine = list(zip(names,marks))

print(combine)

#Enumerate

items = ['Python', 'Java', 'C++']

for i, item in enumerate(items):
    print(i,item)

squares = [x**2 for x in range(1,21) if x % 2 == 0 ]
print(squares)

words = ["hi", "hello", "python", "is", "awesome"]
letters = [word for word in words if len(word)>4]

print(letters)

cubes = [(x,x**3) for x in range(1,6)]
print(cubes)

name = "Praveen"
vowels = "aeiouAEIOU"
extract = [word for word in name if word in vowels]

print(extract)
'''
#datetime module
'''
#Step 1: Import & Basics

import datetime

now = datetime.datetime.now()
print("Current Date and Time:", now)

#Step 2: Extract Individual Parts

print("Year:", now.year)
print("Month:", now.month)
print("Day:", now.day)
print("Hour:", now.hour)
print("Minute:", now.minute)
print("Second:", now.second)

#Step 3: Create Custom Date or Time

custom_date = datetime.datetime(2025, 8, 1, 10, 30, 25)
print("Custom Date and Time:", custom_date)

#Step 4: Formatting Dates (strftime)

print("Formatted:", now.strftime("%d-%m-%Y %H:%M:%S"))

#Step 5: Date Math with timedelta

from datetime import timedelta

tomorrow = now + timedelta(days=1)
print("Tomorrow:", tomorrow)

last_week = now - timedelta(weeks=1)
print("Last Week:", last_week)

birthday = datetime.datetime(2026, 5, 1) 
difference = birthday - now
print("Days until your birthday:", difference.days)
'''
#Regular Expressions (re module)
'''
|----------------------------------------------------|
| Pattern       | Meaning                            |
|---------------|------------------------------------|
| `\d`          | Digit (0–9)                        |
| `\D`          | Non-digit                          |
| `\w`          | Word character (a-z, A-Z, 0-9, \_) |
| `\W`          | Non-word character                 |
| `\s`          | Whitespace                         |
| `.`           | Any character except newline       |
| `^`           | Start of string                    |
| `$`           | End of string                      |
| `[...]`       | Character set                      |
| `+`, `*`, `?` | Quantifiers                        |
|----------------------------------------------------|
'''
