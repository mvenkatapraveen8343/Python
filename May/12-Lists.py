#List
mylist=[100,200,25.5,[1,2],"Praveen",False]

print(mylist)

#Features of list
'''
1)Mutable
2)Ordered
3)Indexeble
4)Heterogenous
'''
#Creating a list

#Empty

empty_list=[]
empty_list=list()

str_list=list("Praveen")

print(str_list)

#Operations on lists
#List concatenation:(+)
list_1=[1,2,3,4,5]
list_2=[6,7,8,9,10]

new_list=list_1+list_2

print(new_list)

#List repetation case :(*)
list_a=["Python","HTML","SQL"]
new_list=list_a*3

print(new_list)

#Accessing elements using indexing
list_A=["Python","HTML","SQL"]

#Zero Based

print(list_A[2])

#Negative Indexing

print(list_A[-1])

print(list_A[-2])

#List Slicing

list=[1,2,3,4,5,6,7,8,9,10]

print(list[3:9])

even_list=list[1::2]

print(even_list)

multiples_3=list[2::3]

print(multiples_3)

#Modifying lists
#Re-assigning
num_list=[3,6,8,12,15,18]
num_list[2]=9

print(num_list)

#Adding new elements
#append:- adds element at the end
num_list=[3,6,9,12,15,18]
num_list.append(21)

print(num_list)

#insert:- add element at any position of list
num_list=[3,6,9,15,18]
num_list.insert(3,12)
print(num_list)

#extend : add new elements to existing list at the end
num_list=[3,6,9,12,15,18]
num_list.extend([21,24,27,30])

print(num_list)

#Deleting Elements
#pop():-Removes last element from the list
num_list=[3,6,9,12,15,18]
num_list.pop()

print(num_list.pop())

print(num_list)

'''--> for removing any particular element from the list ,
then the index value of that element has to be mentioned in pop(). Ex:pop(2)'''

num_list=[3,6,9,12,15,18]
num_list.pop()

print(num_list.pop(2))

print(num_list)

#Remove : 
num_list=[3,6,9,12,15,18]
num_list.remove(15)

print(num_list)

list=[1,2,3,4]
list.remove

#clear: it is used to remove all elements in list
