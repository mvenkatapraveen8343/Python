#While Loop = Condition Based Loop

'''Syntax - While Condition
                Block of Code with Indentation'''
'''
i = 0
while i < 10:
    print("Python")
    i += 1
print('Done')

n = int(input('Enter a Number : '))
i = 1
while i <= n+1:
    print(i)
    i += 1

#Multiples of 4

n = int(input('Enter a Number : '))
i = 4
while i < n:
    print(i)
    i += 4

lst = list(input("Enter the Names :").split(","))
n = len(lst)
index = 0
while index < n:
    print(lst[index])
    index += 1

#Write a Program that will give a Factorial of Given Number

n = int(input('Enter a Number :'))
fact  = 1
i = n
while i >0:
    fact *=i
    i -= 1

print(fact)

#Break - To Exit a Loop Early

num = [1,2,3,4,5,6,7,8,9,0]
search = 7
for i in num:
    print(f"Checking with {i}")
    if i == search:
        print('Found')
        break
 '''

#Write a Program to check given number is Prime Number or not

num = int(input("Enter a Number: "))
if num <= 1:
    print(num, "is not a Prime Number.")
else:
    i = 2
    prime = True

    while i <= num // 2:
        if num % i == 0:
            prime = False
            break
        i += 1
    if prime:
        print(num, "is a Prime number.")
    else:
        print(num, "is not a Prime number.")
