#Membership Check Operation

names_list=["Praveen","Raju","Siva"]

print("Praveen" in names_list)

print("Raju" not in names_list)

#Inplace Sorting and Reversing

str_1="Python"

print(sorted(str_1))

num_list=[89,96,58,20,53]

#Sort

num_list.sort() #Ascending order
print(num_list)

num_list.sort(reverse=True)

print(num_list)

#Reverse

names_list=["Praveen","Raju","Siva","Mahesh"]
names_list.reverse()

print(names_list)

#Count :- It is used to calculate the no.of particular elelments present in the list

list=['P','r','a','v','e','e','n']
count_a=list.count('e')

print(count_a)

#Index

#Builtin Functions

#Length

list=[1,'a',[22,55],2.33]
length=len(list)

print(length)

#Minimum & Maximum

num_list=[2,3,6,8]
max_ele=max(num_list)

print(max_ele)

num_list=[5,0,99.9,11]
min_ele=min(num_list)

print(min_ele)

#Sum

num_list=[5,0,99.9,11]
sum_list=sum(num_list)

print(sum_list)

#Q)Write a logic to find out second largest num in the given list

list_a=[23,22,9,11,45]
list_a.sort() #Ascending order

print(list_a)

second_largest=list_a[4]

print(second_largest)

#Q)Write a logic to find out the middle most element in the list

list_a=[23,22,9,11,45]
middle_index=len(list_a)//2
middle_ele=list_a[middle_index]

print(middle_ele)

#Tuple - It is an immutable collection of heterogenous ordered elements that are enclosed in round paranthesis

'''Characteristics:-
immutable
ordered
indexeble
heterogenous
'''
my_tuple=(2,2.2,False,"Praveen",(23,98),[55,66])

print(my_tuple)
print(type(my_tuple))

#Creating Tuple
#Empty Tuple

empty_tuple1=()

print(empty_tuple1)

empty_tuple2=tuple()

print(empty_tuple2)

str_1="Praveen"
str_tuple=tuple(str_1)

print(str_tuple)

list_tuple=tuple([1,2,3])

print(list_tuple)

single_ele_tuple=(1,)

print(single_ele_tuple)
