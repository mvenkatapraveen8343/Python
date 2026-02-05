#List

#Access List Item
#Indexing

a = [10,100,1000,10000]

print(a[0])

print(a[3])

print(a[-2])

#List Slicing

a = [10,20,30,40,50]

print(a[0:3])

print(a[1:4])

#Change List Item
#Indexing

a = [10,20,30,40,50]
a[3] = 44
a[-3] = 33

print(a)

#Slicing for Multiple Items

a = [10,20,30,40,50]
a[1:4] = 25,35,45

print(a)

#Replaces Values

a = [10,20,30,40,50]
a[4] = 55
a[-2] = 44

print(a)

#Append

a = [10,20,30,40]
a.append(50)

print(a)

#Appending Elements on Different Types

a = [1,"Praveen",47.9,True]
a.append('Raju')

print(a)

#Appending List to List

a = [1,2,3,4,5]
a.append([6,7,8,9])

print(a)

#Extending List to List

a = [1,2,3,4,5]
a.extend([6,7,8,9])

print(a)

a = [1, 2, 3]
b = [4, 5, 6]
a[len(a):] = b

print(a)

#Inserting

a = [10,20,30,40]
a.insert(4,50)
a.insert(2,35)

print(a)

a = ['My','Name',"Praveen"]
a.insert(2,'is')

print(a)

#Remove

a = [10,20,30,40,50]
a.remove(30)

print(a)

a = [10,20,25,30,25,40]
a.remove(25)

print(a)

#Pop

a = [1,2,3,4,5]
a.pop()
a.pop(2)

print(a)

#Delete

a = [1,2,3,4,5,6,7,8,9]
del a[7]

print(a)

a = [1,2,3,4,5,6,7,8,9]
del a[1:7]

print(a)

#Clear

a = [1,2,3,4,5,6,7,8,9]
a.clear()

print(a)

a = [1,2,3,4,5,6,7,8,9]
del a[:]

print(a)
















