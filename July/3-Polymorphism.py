#Polymorphism - Exhibiting many Forms
'''
    A method or operators behaves different on basis of on which object it is called or
    on what data type it is called is known as Polymorphism.
'''
#Different Types of Polymorphism
'''
    1.Method Overriding
    2.Method Overloading
    3.Operator Overloading
'''
#1.Method Overriding - In cases of Inheritance
'''
class Person:

    def __init__(self, name, id_no):

        self.name = name
        self.id_no = id_no

    def display(self):

        print(self.name)
        print(self.id_no)

class Student(Person):

    def __init__(self, name, id_no, batch):

        self.name = name
        self.id_no = id_no
        self.batch = batch

    def display(self):

        print(self.name)
        print(self.id_no)
        print(self.batch)

class Intern(Student):

    def __init__(self, name, id_no, batch, company):

        self.name = name
        self.id_no = id_no
        self.batch = batch
        self.company = company

    def display(self):

        print(self.name)
        print(self.id_no)
        print(self.batch)
        print(self.company)

student_1 = Intern("Praveen","CDH0075","PFS-25","Google")
student_1.display()
'''
