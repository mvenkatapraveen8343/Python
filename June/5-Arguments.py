#Positional Arguments - We pass arguments based on position of parameters

def printing (name1, name2):
    print(f"Student 1 is {name1}")
    print(f"Student 2 is {name2}")

printing("Ram" , "Raj")
printing("Raj" , "Ram")

#Default Arguments - Values to parameters are initialized in function definition

def printing(name1 = "Ram", name2 = "Raj"):
    print(f"Student 1 is {name1}")
    print(f"Student 2 is {name2}")

printing()
printing("Akhil")
printing("Akhil", "John")

#Keyword Arguments - Passing arguments using the parameters

def printing(name1, name2):
    print(f"Student 1 is {name1}")
    print(f"Student 2 is {name2}")

#printing("Ram","Raj","John") - Error
printing(name1 = "Ram", name2 = "Raj")
printing(name1 = "Raj", name2 = "Ram")

#Variable Length Arguments in Functions
#Variable Length Positional Arguments - *args
#Variable Length Keyword Arguments - **kwargs

def print_numbers(*args):
    for i in args:
        print(i)

print_numbers
