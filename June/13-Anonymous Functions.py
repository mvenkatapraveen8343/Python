#Anonymous Functions
'''
These do not have any name and are defined using the keyword "lambda".
So they are also called as "Lambda Functions".

These can have only single step operations but can take multiple arguments.

Return is not necessary, automatically the result of the expression after colon will be returned
'''
#Syntax - lambda arguments : expression

#General Function
'''
def add(a,b):

    return a+b

print(add(3,4))
'''
#Lambda Function
'''
print((lambda a,b : a+b)(10,30))

#
add = lambda a,b : a+b

print(add(20,40))

#
product = lambda a,b,c : a*b*c

print(product(1,2,3))
'''
#Without any arguments
'''
greet = lambda : "Hello World"

print(greet())
'''
#Add 10 to the given number
'''
a = lambda number : number + 10

print(a(33))
'''
#Find the length of a string
'''
len_str = lambda inp_str : len(inp_str)

print(len_str("Praveen"))
'''
#Given number is Even or Odd
'''
even_odd = lambda num : num % 2 == 0

print(even_odd(128780))
print(even_odd(128789))
'''
#Used Cases - It can be used with other functions like map, filter, sorted.

#General usage of Map
'''
lst = ['1','2','3','4']

num_lst = lst #list(map(int,lst))

print(num_lst)
'''
#Map
'''
lst = [1,2,3,4]

modified_lst = list(map(lambda x : x ** 2, lst))

print(modified_lst)
'''
#Filter - To filter values from given iterable based on whether the function is returning
#         True or False for a particular element.
'''
lst = [45, 67, 32, 90, 48]

even_lst = list(filter(lambda x : x % 2 == 0,lst))

print(even_lst)
'''
#Sorted - Used to sort given iterable and returns a list after sorting
'''
str_lst = ["Apples","Dog","Camel","Ball"]

sorted_lst = sorted(str_lst, key = lambda ele : len(ele))

print(sorted_lst)
'''
#Double each number in a list
'''
lst = [1,3,5,7]

doubled_lst = list(map(lambda x : x +x, lst))

print(doubled_lst)
'''
#Filter out odd numbers
'''
lst = [5,10,15,20,25,30]

odd_lst = list(filter(lambda x : x % 2 != 0,lst))

print(odd_lst)
'''
#Convert a list of strings to their uppercase versions
'''
words = ["hello","world","python"]

words_lst = lambda words : list(map(str.upper, words))

print(words_lst(words))
'''
#Get length of strings
