#Print Left Angled Triangle
'''
n = int(input("Enter no. of Rows : "))

for i in range(1,n+1):
    print(" "*(n-i)+"*"*i)
'''
#Print Right Angled Triangle
'''
n = int(input("Enter no. of Rows : "))

for i in range(1,n+1):
    print(""*(n-i)+"*"*i)
'''
#Print Half Pyramid with Numbers
'''
n = int(input("Enter No. of Rows : "))

for i in range (1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()
'''
#Print a Diamond
'''
n = int(input("Enter number of Rows : "))

for i in range(1, n + 1):
    print(" " * (n - i) + "* " * i)

for i in range(n - 1, 0, -1):
    print(" " * (n - i) + "* " * i)
'''
