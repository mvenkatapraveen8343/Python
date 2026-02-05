#Directory
'''
for i in dir(__builtins__):
    print(i)

help(type)

print(pow(2,3))
print(round(35.4999996))
'''
#Enumerate - To add counter or index to every element in an iterable. It generates a tuple
#            index and value for every item
'''
lst = ["a","b","c","d"]

for i in enumerate(lst):
    if i[1] == "c":
        print(i[0])
'''
#Zip - Mutable iterables can be joined together element-wise
'''
lst1 = ["a","b","c","d"]
lst2 = [1,2,3,4]

print(list(zip(lst1,lst2)))
for i in zip(lst1,lst2):
    print(i)
'''
#Is Instance - To check if an object belongs to particular type
'''
print(isinstance("abc",str))
print(isinstance("abc",int))
'''
