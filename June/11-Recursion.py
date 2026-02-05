#Recursion - A function calling itself to solve smaller instances of the same problem.

#Print Hello World 10 times
'''
def print_hello_world(n):

    #Base Condition
    if n == 0:
        return

    print("Hello World")
    print_hello_world(n-1)

    return

print_hello_world(10)
'''
#Print factorial of a number

def factorial(n):

    #Base Condition
    if n == 0 :
        return 1
    else:
        return n*factorial(n-1)

    
print(factorial(10))
