#Even or Odd
'''
def number(n):
    if n%2==0:
        return f"{n} is Even Number"
    else:
        return f"{n} is Odd Number"

n = int(input("Enter a Number : "))
print(number(n))
'''
#Multiplication Table
'''
n = int(input("Enter a number : "))

for i in range(1,11):
    print(f"{n} x {i} = {n*i}")
'''
#Factorial of a given number
'''
def factorial(n):
    if n == 0:
        return 1
    return n*factorial(n-1)

n = int(input("Enter a number : "))
print(factorial(n))
'''
#Fibonacci Number
'''
def fibonacci_number(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci_number(n-1) + fibonacci_number(n-2)

n = int(input("Enter a number : "))
print(fibonacci_number(n))
'''
#Check a number is Prime Number or not
'''
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

n = int(input("Enter a number : "))

if is_prime(n):
    print(f"{n} is a Prime Number")
else:
    print(f"{n} is not a Prime Number")
'''
#Composite Number
'''
def composite_number(num):
    if num <= 1:
        return "Neither Prime Nor Composite Number"

    for i in range(2, int(num**0.5) + 1):

        if num % i == 0:
            return "Composite Number"

    else:
        return "Prime Number"

num = int(input("Enter a number : "))
print(composite_number(num))
'''
#Palindrome - String
'''
user_input = input("Enter the Input : ").upper()

if user_input == user_input[::-1]:
    print("Palindrome")

else:
    print("Not a Palindrome")
'''
#Palindrome - Number
'''
num = int(input("Enter a number : "))

original = num

reverse = 0
while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num //= 10

if original == reverse:
    print("Palindrome Number")
else:
    print("Not a Palindrome Number")
'''
#Fibonnacci Series
'''
a = 0
b = 1

num = int(input("Enter a Number : "))

for i in range(num):

    a,b = b, a+b
    print(a)
'''
