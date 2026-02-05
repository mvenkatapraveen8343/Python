#Print Square of Stars
'''
n = int(input("Enter a Number : "))

for i in range(0,n):
    print("* "*n)


n = int(input("Enter a Number : "))

for i in range(0,n):
    print(f'{n} '*n)
'''
#Print a Hollow Square
'''
n=int(input("Enter the rows: "))
size=n
for i in range(size):
    for j in range(size):
        if i == 0 or i == size - 1 or j == 0 or j == size - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
'''
#Print a Rectangle
'''
length = int(input('Enter Length : '))
breadth = int(input('Enter Breadth : '))
char = input("Enter the Character you want to Print : ")


for i in range(0,breadth):
    if i == 0 or i == breadth-1:
        print(char*length)
    else:
        print(char+" "*(length-2) + char)
'''
#Converting the rectangle to hollow square
'''
l = int(input("Enter length: "))
b = int(input("Enter breadth: "))
char = input("Enter the character you want: ")
for i in range(0,b):
    if i == 0 or i == b-1:
        print(char * 1)
    else:
        print(char + " " *(1-2) +char)
'''
