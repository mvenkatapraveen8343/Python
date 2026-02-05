#Loops - They help us to do a task repeatedly.
#For Loop - It repeats the task for specified number of times
#While Loop - It repeats the task based on Condition

#For Loop - Iterables
#Syntax - for var_name in iterable :
#                   block of code
'''
lst = [1,2,3,4,5]

for element in lst:
    print(element)
    
#Range()

for i in range(0,10):
    print(i)
#    print("Python")

#
str_1 = 'hello'

for element in str_1:
    print(element)

#
n = int(input('Enter a Number for Squares : '))

for number in range(1,n+1):
    print(number**2)

#
x = list(map(int,input().split()))

variable = 0

for element in x:
    variable = variable + element
    
print(variable)

x = list(map(int,input().split()))

variable = 15

for number in x:
    variable = variable * number
    
print(variable)
'''

x = input("Enter the List : ")
char = " "
for element in x:
    char +=element
    
print(char)




















