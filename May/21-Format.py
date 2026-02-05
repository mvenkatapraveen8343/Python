'''Output Formatting = comma based
                                     % based
                                     formatted string
                                     format method'''

#Comma Based Formatting
'''
Name = "Praveen"
Marks = 50
Average = 45.8
Status = True

print("Name:",Name,"Marks:",Marks,"Average:",Average,"Status:",Status)

num_1 = 45
num_2 = 25
#Sum of given two numbers is sum_value

print('Sum of given two numbers is',num_1+num_2)

list_1 = input("Enter list: ").split()
print("The items in the list are: ",list_1)

#% Based Formatting

#%s

Name = input()
Marks = 60
Average = 49.5
Status = True

print('The Name of the Student is %s ' %Name)

#%.nf

float_var = float(input())

print('The value entered is: %.2f' %float_var)

#Formatted String Literals = F-Strings

Name = input()
Age = int(input())

print(f'The Name of the Person is {Name} and Their Age is {Age}.')

num_1 = int(input())
num_2 = int(input())

print(f'The Sum of Two Numbers is : {num_1+num_2}')
print(f'num_1 > num_2 : {num_1>num_2}')

#The Middle Most Element in the List :

list_1 = [20,30,40,50,60]
b = len(list_1)//2

print(f'The Middle Most Element in the List: {list_1[b]}')

#Format

#String.Format(value_1,value_2)
Name = input()
Age = int(input())

print('The Name of the Person is {} and Their Age is {}'.format(Name,Age))
'''
#The Values in the Group are Unique : True/False

a = input().split()
b = set(a)
unique = (len(a) == len(b))

print(f'The Values in the Group are Unique : {unique}')














