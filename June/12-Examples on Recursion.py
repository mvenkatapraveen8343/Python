#Sum of First N Natural Numbers
'''
def natural_numbers(n):
    sum = 0
    if n == 1:
        return 1
    else:
        return n+natural_numbers(n-1)

print(natural_numbers(4))
print(natural_numbers(10))
'''
#Power of a Number
'''
def power(a,b):
    
    if b==0:
        return 1
    else:
        return a**b

print(power(4,6))
'''
#OR
'''
def power(a,b):

    if b==0:
        return 1

    return a*power(a,b-1)

print(power(10,3))
'''
#Fibonacci Number
'''
def fibonacci_number(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    
    return fibonacci_number(n-1) + fibonacci_number(n-2)

n = int(input("Enter a Number : "))
print(fibonacci_number(n))
'''
#Sum of Digits of a Positive Number
'''
def sum_of_number(n):
    if n == 0:
        return 0
    return (n%10) + sum_of_number(n//10)

n = int(input("Enter a Number : "))
print(sum_of_number(n))
'''
