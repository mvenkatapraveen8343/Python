'''def sentence (*args):
    sent = " ".join(args)
    return sent

print(sentence("This","is","Python"))
print(sentence("Myself","Mahamkali","Venakata","Praveen"))

#Variable Length Keyword Arguments - **kwargs
#Creates a dictionary with name kwargs and store as key value pairs

def printing(**kwargs):
    for key,value in kwargs.items():
        print(f"{key} = {value}")

printing(Institute = "Codegnan")
printing(Institute = "Codegnan", Batch = "PFS-25")

#Write a function to generate bill

def generate_bill(**kwargs):
    total = 0
    for price in kwargs.values():
        total += price

    return total

print(generate_bill(Shoes = 1200,Bag = 1500,Watch =2000))
print(generate_bill(Shoes = 1200,Bag = 1500,Watch =2000,Goggles = 1000))

#Write a function to give Grades

def grades(**kwargs):
    total_marks = 0
    for marks in kwargs.values():
        total_marks += marks

    n = len(kwargs)

    average = total_marks/n

    if average >= 90:
        return "Grade-A"
    elif average <90 and average >=70:
        return "Grade-B"
    elif average <70 and average >=50:
        return "Grade-C"
    elif average <50 and average >=35:
        return "Grade-C"
    else:
        return "Fail"

print(grades(Physics = 90, Maths = 80,  Chemistry = 70))

#Scope of a Variable - Region in which a variable can be accessed
#1.Local Scope
#2.Global Scope

#
def rectangle_area(l,b):

    area = l*b #Local Scope
    print("Inside Function")
    print(area)

rectangle_area(3,5)
print("Outside Function")
print(area)

#
x = 5 #Global Scope

def printing():
    x = 10 #Local Scope
    print("Inside Function : ")
    print(x)

printing()
print("Outside Function : ")
print(x)

#Modification of GLobal Scope

x = 5 #Global Scope

def printing():
    global x
    x += 5 #Local Scope
    print("Inside Function : ")
    print(x)

printing()
print("Outside Function : ")
print(x)
'''
