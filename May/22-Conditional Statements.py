'''#Conditional Statements = They execute a block of code based on certain condition is True or False

if statement
if - else statement
if - else - else statement
nested conditional statements'''

#if statement = When we know the outcome when certain condition is True
#Syntax - if condition : Block of code with indentation
'''
num = int(input('Enter a number : '))
if num > 0:
    
    print("Positive Number")
    print("Task Done")

print("Good")

num_1 = int(input('Enter a number 1 : '))
num_2 = int(input('Enter a number 2 : '))
if num_1 % num_2 ==0:

    print(f'{num_1} is a multiple of {num_2}')
'''
#if - else statement = When we know the outcomes of True or False for a condition
#Syntax -
#if condition = block of code with indentation
#else = block of code with indentation
'''
num = int(input('Enter a Number : '))
if num>=0:
    print('Positive Number')
else:
    print('Negative Number')

a = int(input('Enter a Number : '))
if a%2 == 0:
    print('Even Number')
else:
    print('Odd Number')

a = input('Enter a String : ').lower()
b = a[::-1]
if b == a:
    print("Palindrome")
else:
    print('Not a Palindrome')

a = input('Enter an Alphabet : ').lower()
vowel = 'aeiou'
if a in vowel:
    print("Vowel")
else:
    print('Consonant')
'''











    
