#Set - Set is a mutable collection of unique unordered and immutable items

set_1 = {1,2.2,"Python",(1,2,3)}
print(set_1)

'''
empty_set = {}    #Result - Dictionary
print(type(empty_set))
'''

empty_set = set()
print(empty_set)

str_set = set("Python")
list_set = set([1,2,3,4,5,6])
dict_set = set({'Name':"Praveen",'Batch':"PFS-25"})

print(str_set)
print(list_set)
print(dict_set)

#Operations on Sets

#add() - Adding Single Element

num_set = {1,2,3,4}
num_set.add(5)
num_set.add(6)
num_set.add(7)
num_set.add(8)

print(num_set)

#update() - Adding Multiple Elements

num_set.update({9,10,11,12})

print(num_set)

#remove() - Removing Elements

even_set = {2,4,6,8,9,10}
even_set.remove(9)
#even_set.remove(11) - Shows Keyword Error

print(even_set)

#discard()

odd_set = {1,3,5,6,7,9}
odd_set.discard(6)
#odd_set.discard(8) - Program Runs

print(odd_set)

#pop() - Removes the first Element Automatically

even_set.pop()

print(even_set)

#clear()

odd_set.clear()
print(odd_set)

#Membership Check - in, not in

print(4 in even_set)
print(4 not in even_set)

#Set Operations

class_1 = {'Chair', 'Chair', 'Screen', 'Fan', 'Fan', 'Projector'}
class_2 = {'Chair', 'Chair', 'Screen', 'Fan', 'AC'}

print(class_1)
print(class_2)

#Union - |

infrastructure = class_1|class_2
print(infrastructure)

infrastructure = class_1.union(class_2)
print(infrastructure)

#Intersection - &

common_infra = class_1&class_2
print(common_infra)

common_infra = class_1.intersection(class_2)
print(common_infra)

#Difference - -

different_infra = class_1-class_2
print(different_infra)

different_infra = class_2-class_1
print(different_infra)

different_infra = class_1.difference(class_2)
print(different_infra)

different_infra = class_2.difference(class_1)
print(different_infra)

#Symmetric Difference - ^

elements = class_1^class_2
print(elements)

elements = class_1.symmetric_difference(class_2)
print(elements)
