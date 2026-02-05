#Function - A function is a block of code that do a specific task.

#Syntax -
'''
def fun_name(parameters):
    block of code
        return code
'''
#def - Keyword to define function
#fun_name - Name of the function

def num_type(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"
    print("task done")


print(num_type(21))
print(num_type(21+52))
print(num_type(21-25))
print(num_type(210.5))
print(num_type(2024*2))
print(num_type(21017/2))

#

def var_name(string):
    if len(string) >= 5:
        string_var = string[1:]
        if string[0].isalpha() and string_var.isdigit():
            return True
        else:
            return False

print(var_name("P8343"))
print(var_name("PRAVEEN8343"))

#

def list_average(num_list):
    sum_num = sum(num_list)
    n = len(num_list)

    average = sum_num/n

    return average

print(list_average([10,20,30,40,50,60,70,80,90]))

def greet():
    print("Hello World !")
    print("Welcome to Python")

greet()
