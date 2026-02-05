#Generators
'''
It is a special kind of character in python that will return a series
of values overtime on demand.

It is use yield inplace of return.

Unlike our usual functions that stop after reaching return statement,
that pause and continue when they reached yield
'''
#Yield - It is a Keyword
#It is used to pause the execution of a function and store the state of execution.

#next() - It is a built-in-function
#It is used to resume the execution of function until it reaches the next yield statement. 

#These both are used in combination to generate series of values on demand
#while we are using generator functions
'''
def numbers(n):

    for i in range(1,n+1):
        yield i

n = int(input("Enter a number : "))

num_lst = numbers(n)

print(next(num_lst))
print(next(num_lst))
print("I am M.Venkata Praveen")
print(next(num_lst))
print("Python Full Stack Developer")
print(next(num_lst))
print(next(num_lst))
'''
#Multiplication Table of a given number
'''
def multiply(num):

    for i in range(1,10+1):
        yield f"{num} x {i} = {num*i}"

n = int(input("Enter a number : "))

multiplication_table = multiply(n)

print(next(multiplication_table))
print(next(multiplication_table))
print(next(multiplication_table))
print(next(multiplication_table))
print(next(multiplication_table))
print(next(multiplication_table))
print(next(multiplication_table))
print(next(multiplication_table))
print(next(multiplication_table))
print(next(multiplication_table))
'''
#Print N numbers
'''
def infinity(n):
    while n >= 0:
        n += 1
        yield n

n = 0

numbers = infinity(n)

for i in range(1,100):
    print(next(numbers))
'''
#Prime Numbers

def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    else:
        return True

def prime_generator():
    num = 2
    while True:
        if is_prime(num):
            yield num
        num += 1

n = 100
prime_num = prime_generator()
for i in range(n):
    print(next(prime_num))

