#Access Modifiers
'''
    Access modifiers are usually used to declare the scope of a variables or methods written inside a class

    1.Public Access Modifier
    2.Protected

    It is just a convention saying that do not modify this variable until and unless
    it is very necessary as it is a protected variable

    3.Private

    Python uses __ before variables and methods to declare them as private

    These are accessible only inside the class in which they are defined

    Python usually stores them as _<class_name>.__<var_name>.

    So we can access them using this technique is called as name mangling
'''
#Getter Methods
'''
    Functions in the class that interact with private variables and
    help in fetching those values outside the class    
'''
#Setter Methods
'''
    Functions in the class that interact with private variables and
    help in modifying them from outside that class
'''
#Encapsulation
'''
    It is the principle of Object Oriented Programming that refers to the bundling of
    related attributes and methods together using class as single entity

    It also helps in restriction to access certain components in a class
    using access modifiers while bundling them
'''
'''
class bankaccount:

    bank = "SBI"

    def __init__(self, account_no, name, balance):

        self.acc_no = account_no
        self._name = name
        self.__balance = balance

    #Getter Method

    def balance(self):

        print(self.__balance)

    #Setter Method

    def deposit(self, amount):

        if amount > 0:
            self.__balance += amount
            print(amount,"₹ Amount Deposited Successfully")

        else:
            print("Invalid Amount")

    def withdraw(self, amount):
        if amount < self.__balance:
            self.__balance -= amount
            print(amount,"₹ Amount Withdrawn Successfully")

        else:
            print("Invalid Amount")            

account1 = bankaccount("38583658431", "Mahamkali Venkata Praveen", 120000)
account1.balance()
amount = int(input("Enter the Amount to Deposit : "))
account1.deposit(amount)
account1.balance()
amount = int(input("Enter the Amount to Withdraw : "))
account1.withdraw(amount)
account1.balance()
'''
#Product Price Tracker
'''
class Product:
    def __init__(self, product_id, product_name, price, stock):
        self.product_id = product_id           
        self.product_name = product_name       
        self.__price = price                   
        self.__stock = stock                  

    def set_price(self, new_price):
        if new_price > 0:
            self.__price = new_price
            print(f"Price updated to ₹{new_price}")
        else:
            print("Invalid price. Price not updated.")

    def update_stock(self, units):
        if units > 0:
            self.__stock = units
            print(f"Stock updated to {self.__stock} units.")
        else:
            print("Invalid stock update. Stock cannot go below 0.")

    def get_price(self):
        return self.__price

    def get_stock(self):
        return self.__stock
       
product_id = input("Enter th Product ID : ")
product_name = input("Enter the Product Name : ")
price = float(input("Enter the Price : "))
stock = int(input("Enter the Number of Stocks : "))

product = Product(product_id, product_name, price, stock)

new_price = float(input("Enter New Price : "))
product.set_price(new_price)

units = int(input("Enter the No. of Units : "))
product.update_stock(units)

print("Present Price of Product : ",product.get_price())
print("Present Available Stock :",product.get_stock())
'''
#Student Performance Evaluator
'''
class Student:

    def __init__(self, student_id, name, marks):

        self.student_id = student_id
        self.name = name
        self.__marks = marks
        self.__grade = self.grade_calculation()

    def grade_calculation(self):
        
        if self.__marks >= 90:
            return "A"

        elif self.__marks >= 75:
            return "B"

        elif self.__marks >= 50:
            return "C"

        else:
            return "F"

    def set_marks(self, new_marks):
        if 0 <= new_marks <= 100:
            self.__marks = new_marks
            self.__grade = self.grade_calculation()
        else:
            print("Invalid Marks.")

    def get_marks(self):
        return self.__marks

    def get_grade(self):
        return self.__grade
        
student_id = input("Enter Student ID : ")
name = input("Enter Student Name : ")
marks = float(input("Enter Marks : "))

student_1 = Student(student_id, name, marks)

print(student_1.get_marks())
print(student_1.get_grade())

new_marks = float(input("Enter New Marks : "))

student_1.set_marks(new_marks)
print(student_1.get_marks())
print(student_1.get_grade())
'''
#Online Course Enrollment
'''
class Course:

    def __init__(self, course_id, course_name, fee, enrolled_details):

        self.id = course_id
        self.name = course_name
        self.__fee = fee
        self.__enrolled = enrolled_details

    def set_fee(self, new_fee):
        if new_fee > 0:
            self.__fee = new_fee
        else:
           print("Invalid Amount.")

    def enroll_students(self, count):
        if count >= 0:
            self.__enrolled += count
        else:
            print("Invalid Enrollement")

    def get_fee(self):
        return self.__fee

    def get_enrolled_students(self):
        return self.__enrolled

course_id = input("Enter Course ID : ")
course_name = input("Enter Course Name : ")
fee = float(input("Enter Fee : "))
enrolled_students = int(input("Enter Enrolled Students : "))

course_1 = Course(course_id, course_name, fee, enrolled_students)

new_fee = float(input("Enter New Fee : "))
course_1.set_fee(new_fee)
print(course_1.get_fee())

count = int(input("Enter New Students : "))
course_1.enroll_students(count)
print(course_1.get_enrolled_students())
'''
#Library Book Record

class Book:

    def __init__(self, book_id, title, copies_available):

        self.id = book_id
        self.title = title
        self.__copies = copies_available
        self.__borrowed_count = 0

    def borrow_book(self):
        if self.__copies > 0:
            self.__copies -= 1
            self.__borrowed_count += 1
            print("Book Borrowed.")

        else:
            print("No Copies Available")

    def return_book(self):
        self.__copies += 1
        print("Book Returned.")

    def get_available_copies(self):
        return self.__copies

    def get_borrowed_count(self):
        return self.__borrowed_count

book_id = input("Enter the Book ID : ")
title = input("Enter the title of Book : ")
copies_available = int(input("Enter the No.of Copies Available : "))

book = Book(book_id, title, copies_available)

book.borrow_book()
print("Borrow Count:",book.get_borrowed_count())
print("Available Copies:",book.get_available_copies())

book.return_book()
print("Return Books Count:",book.get_borrowed_count())
print("Available Copies:",book.get_available_copies())
