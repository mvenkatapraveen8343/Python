#University Management System

from abc import ABC, abstractmethod

class Person(ABC):

    def __init__(self, name, college_name, id_no):

        self.name = name
        self.college_name = college_name
        self.id_no = id_no

    @abstractmethod

    def get_role(self):

        pass

    def basic_details(self):
        
        print(f"Name : {self.name}")
        print(f"College Name : {self.college_name}")
        print(f"ID : {self.id_no}")

class Student(Person):

    def __init__(self, name, college_name, id_no, branch):

        super().__init__(name, college_name, id_no)
        self.branch = branch

    def get_role(self):

        print("Role : Student")

    def student_details(self):

        super().basic_details()
        self.get_role()
        print(f"Branch : {self.branch}")
        print("=========================================")

class TeachingStaff(Person):

    def __init__(self, name, college_name, id_no, branch, subject):

        super().__init__(name, college_name, id_no)
        self.branch = branch
        self.subject = subject

    def get_role(self):

        print("Role : Teaching Staff")

    def staff_details(self):

        super().basic_details()
        self.get_role()
        print(f"Branch : {self.branch}")
        print(f"Subject : {self.subject}")
        print("=========================================")

class NonTeachingStaff(Person):

    def __init__(self, name, college_name, id_no, branch, work):

        super().__init__(name, college_name, id_no)
        self.branch = branch
        self.work = work

    def get_role(self):

        print("Role : Non Teaching Staff")

    def non_staff_details(self):

        super().basic_details()
        self.get_role()
        print(f"Branch : {self.branch}")
        print(f"Work : {self.work}")
        print("=========================================")

class University:

    university_name = "JNTU-Kakinada"

    def __init__(self):

        self.students = []
        self.teaching_staff = []
        self.non_teaching_staff = []

    def add_person(self, person):

        if isinstance(person, Student):
            self.students.append(person)

        if isinstance(person, TeachingStaff):
            self.teaching_staff.append(person)

        if isinstance(person, NonTeachingStaff):
            self.non_teaching_staff.append(person)

    def remove_person(self, person):

        if isinstance(person, Student):
            self.students.remove(person)

        if isinstance(person, TeachingStaff):
            self.teaching_staff.remove(person)

        if isinstance(person, NonTeachingStaff):
            self.non_teaching_staff.remove(person)

    def candidate_details(self):

        print("=========================================")        
        print("*************STUDENT DETAILS*************")
        print("=========================================")
        
        if self.students:
            
            for student in self.students:
                student.student_details()

        else:
            print("Student Details not found")

        print("=========================================")
        print("*********TEACHING STAFF DETAILS*********")
        print("=========================================")
        
        if self.teaching_staff:
            
            for staff in self.teaching_staff:
                staff.staff_details()
                
        else:
            print("Teaching Staff Details not found")

        print("=========================================")
        print("*******NON TEACHING STAFF DETAILS*******")
        print("=========================================")
        
        if self.non_teaching_staff:
            
            for non_staff in self.non_teaching_staff:
                non_staff.non_staff_details()
                
        else:
            print("Non Teaching Staff Details not found")

    @classmethod

    def university_details(cls):

        print("=========================================")
        print(f"University : {cls.university_name}")
        print("=========================================")

    @staticmethod

    def greet():

        print("Welcome to University Management System")
        
def Main():

    u = University()
    u.university_details()
    u.greet()

    while True:

        print("=========================================")
        print("Choose the one option from the following.")
        print("1.Student Registration")
        print("2.Teaching Staff Registration")
        print("3.Non Teaching Staff Registration")
        print("4.Remove Candidates")
        print("5.Candidates Info")
        print("6.Exit")
        print("=========================================")

        choice = int(input("Please enter your Choice : "))

        if choice == 1:

            name = input("Enter the Student Name : ")
            college_name = input("Enter the College Name : ")
            id_no = input("Enter the ID No : ")
            branch = input("Enter the Branch : ")

            student = Student(name, college_name, id_no, branch)
            u.add_person(student)
            print("Student Details Added Successfully")

        elif choice == 2:

            name = input("Enter the Teaching Staff Name : ")
            college_name = input("Enter the College Name : ")
            id_no = input("Enter the ID No : ")
            branch = input("Enter the Branch : ")
            subject = input("Enter the Subject : ")

            teaching = TeachingStaff(name, college_name, id_no, branch, subject)
            u.add_person(teaching)
            print("Teaching Staff Details Added Successfully")

        elif choice == 3:

            name = input("Enter the Non Teaching Staff Name : ")
            college_name = input("Enter the College Name : ")
            id_no = input("Enter the ID No : ")
            branch = input("Enter the Branch : ")
            work = input("Enter the Work : ")

            non_teaching = NonTeachingStaff(name, college_name, id_no, branch, work)
            u.add_person(non_teaching)
            print("Non Teaching Staff Details Added Successfully")

        elif choice == 4:

            print("Select the option")
            print("1.Student")
            print("2.Teaching Staff")
            print("3.Non-Teaching Staff")

            option = int(input("Please enter your Option : "))

            if option == 1:
                person_id = input("Enter the ID No : ")

                for i in u.students:

                    if i.id_no == person_id:
                        u.remove_person(i)
                        print("Student Details Removed Successfully")
                        break

                else:
                    print("Invalid Student Details")

            elif option == 2:
                person_id = input("Enter the ID No : ")

                for i in u.teaching_staff:

                    if i.id_no == person_id:
                        u.remove_person(i)
                        print("Teaching Staff Details Removed Successfully")
                        break

                else:
                    print("Invalid Teaching Staff Details")

            elif option == 3:
                person_id = input("Enter the ID No : ")

                for i in u.non_teaching_staff:

                    if i.id_no == person_id:
                        u.remove_person(i)
                        print("Non Teaching Staff Details Removed Successfully")
                        break

                else:
                    print("Invalid Non Teaching Staff Details")

        elif choice == 5:

            u.candidate_details()

        elif choice == 6:
            print("================Thank You================")
            break
        
Main()
