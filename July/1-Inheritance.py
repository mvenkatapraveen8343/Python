#Inheritance
'''
    Inheritance is a concept of Object Oriented Programming where a child class
    inherits attributes and properties from a parent class.
'''
#Types of Inheritance
'''
    1.Single Inheritance - A child inherits from only one parent class

    2.Multiple Inheritance - A child class inherits from more than one parent class

    3.Hierarchical Inheritance - A parent class having more than one child class

    4.Multi Level Inheritance - A child class inheriting from a class that is already inherited from some other class

    5.Hybrid Inheritance - If a class shows two or more types of inheritances
'''

class Person:

    def __init__(self, name, id_no, mail):

        self.name = name
        self.id_no = id_no
        self.mail = mail

    def person_details(self):

        print("Name :",self.name)
        print("ID No :",self.id_no)
        print("Mail :",self.mail)

class College:

    def __init__(self, college_name):
        self.college_name = college_name

    def college_details(self):
        print("College Name :",self.college_name)
        print("Your Academics over here.")

class Student(Person, College):

    def __init__(self, name, id_no, mail, batch, college_name):

        Person.__init__(self, name, id_no, mail)
        College.__init__(self, college_name)
        self.batch = batch

    def student_details(self):
        print("Batch :",self.batch)

class Employee(Person):

    def __init__(self, name, id_no, mail, role):

        super().__init__(name, id_no, mail)
        self.role = role

    def employee_details(self):
        super().person_details()
        print("Role :",self.role)

class Intern(College, Employee):

    def __init__(self, college_name, name, id_no, mail, role):

        College.__init__(self, college_name)
        Employee.__init__(self, name, id_no, mail, role)

    def intern_details(self):

        Employee.employee_details(self)                          
        print("He is an Intern which is also a Student in Other College.")

class Mentor(Employee):

    def __init__(self, name, id_no, mail, role, subject):

        super().__init__(name, id_no, mail, role)
        self.subject = subject

    def mentor_details(self):
        super().employee_details()
        print("Subject :",self.subject)

person_1 = Person("Praveen", "CDH0075", "mvenkatapraveen@gmail.com")
person_1.person_details()

college_1 = College("Amrita Sai")
college_1.college_details()

student_1 = Student("Praveen", "CDH0075", "mvenkatapraveen@gmail.com","PFS-25", "Amrita Sai")
student_1.student_details()

employee_1 = Employee("Praveen", "CDH0075", "mvenkatapraveen@gmail.com", "CEO")
employee_1.employee_details()

intern_1 = Intern("Amrita Sai", "Praveen", "123456", "mvenkatapraveen@gmail.com", "Intern")
intern_1.intern_details()

mentor_1 = Mentor("Praveen", "CDH0075", "mvenkatapraveen@gmail.com", "Mentor", "Python")
mentor_1.mentor_details()
