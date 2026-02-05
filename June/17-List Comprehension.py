#List Comprehension

'''It is a programming block which helps us to create list from an iterable using a
single line of code that combines for loop with conditional statements whenever necessary.'''

#Syntax - [Expression for item in iterable]

#Squares of Numbers for N numbers
#General Approach
'''
n = int(input("Enter a number : "))

squares = []

for num in range(1,n+1):
    squares.append(num**2)

print(squares)
'''
#
'''
n = int(input("Enter a number : "))

squares = [i**2 for i in range(1,n+1)]

print(squares)
'''
#Print the N numbers
'''
n = int(input("Enter a number : "))

lst = [i for i in range(1,n+1)]

print(lst)
'''
#Double the list of numbers
'''
lst = list(map(int,input("Enter the list : ").split()))

doubled_lst = [i*2 for i in lst]

print(doubled_lst)
'''
#Even numbers squares for N numbers
'''
n = int(input("Enter a number : "))

even_squares = [i**2 for i in range(1,n+1) if i**2%2==0]

print(even_squares)
'''
#Remove Consonats in word
'''
word = input("Enter a word : ")

char_lst = [char for char in word if char in "aeiouAEIOU"]

print(char_lst)
'''
#Remove Vowels in word
'''
word = input("Enter a word : ")

char_lst = [char for char in word if char not in "aeiouAEIOU"]

print(char_lst)
'''   
#List comprehension with If-Else Conditional Statement

#Replace numbers with Even and Odd
'''
lst = list(map(int,input("Enter a Number : ").split()))

even_odd = ["Even" if i%2==0 else "Odd" for i in lst]

print(even_odd)
'''
#Replace word with Vowel and Consonant
'''
lst = input("Enter a Word : ")

vowel_consonant = ["Vowel" if char in "aeiouAEIOU" else "Consonant" for char in lst]

print(vowel_consonant)
'''
#List Comprehension with Nested-For

#Generate All Pairs from Number and Character Lists
'''
num_lst = list(map(int,input("Enter the Numbers List : ").split()))
char_lst = input("Enter the Character List : ").split()
"""
new_lst = []
for i in num_lst:
    for j in num_lst:
        new_lst.append(i,j)
"""
new_lst = [(i,j) for i in num_lst for j in char_lst]

print(new_lst)
'''
#Print N numbers
'''
n = input("Enter a number : ")

lst = [char for char in n if char in "aeiouAEIOU"]

print(lst)
'''
#Prime Numbers
'''
num = int(input("Enter a number : "))

prime_numbers = [n for n in range(2, num + 1) if all(n % i != 0 for i in range(2, int(n**0.5) + 1))]

print(prime_numbers)
'''
