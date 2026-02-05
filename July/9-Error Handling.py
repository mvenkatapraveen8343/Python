#Error
'''
    Any problem in the program which makes it crash is called an ERROR

    1.Syntax Errors
    These can be removed by making corrections in the syntax

    2.Runtime Errors
    These are called as Exceptions

    Python has it's own mechanism called as Exception Handling.
'''
#It handles these types of Errors :

#Examples :
'''    
    NameError: name 'x' is not defined

    ValueError: invalid literal for int() with base 10: 'Python'

    TypeError: unsupported operand type(s) for +: 'int' and 'str'

    IndexError: list index out of range

    KeyError: 'place'

    ZeroDivisionError: division by zero 
'''
#Exception Handling Mechanism
'''
Python uses four blocks of codes to handle exceptions

They are

1.Try

    The code that is expected to have an error is present in try block

    This will be in first block always

2.Except

    This runs when there is an error in try block

    This can handle generally or any specific errors

    This block does not run in case there is no error in try block

3.Else

    This runs only when there is no error in try block

    This can be used to print results if the try block has run successfully

4.Finally

    This block always runs independent of errors in try block

    This is used to free up resources or to let the user know that the exception handling
    has been done successfully
'''
'''
try:
    num_1 = int(input("Num 1 : "))
    num_2 = int(input("Num 2 : "))
    
    ans = num_1/num_2

except ZeroDivisionError:

    print("You cannot divide any number with Zero")

except ValueError:

    print("You entered Non Integer Value")

else:

    print(ans)

finally:

    print("Exception Handling Executed Successfully")
'''
#Write a logic to print the element present at particular index in a given list
#List and the index will be given as input. Use exception Handling for fetching the value
#None should be output in case the particular index is not present

try:
    a = [1,2,3,4,5]
    index = int(input("Enter the Index : "))
    print(a[index])

except IndexError:

    print("You are given out of Range index")

except ValueError:

    print("You are given invalid Input")

else:

    print("Element Printed Successfully")

finally:

    print("Successfully Executed")
