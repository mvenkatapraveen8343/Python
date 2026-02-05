#Check if a number is divisible by 5
'''
number = int(input("Enter a number: "))

if number % 5 == 0:
    print("The number is divisible by 5.")
else:
    print("The number is not divisible by 5.")

#Check if a person is eligible to vote

age = int(input("Enter your age: "))
if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")

#Grade evaluation system
    
score = int(input("Enter your score: "))

if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
else:
    if score >= 60:
        print("Grade: D")
    else:
        print("Grade: F")

#Number classification
        
num = int(input("Enter a number: "))

if num >= 0:
    if num == 0:
        print("The number is zero.")
    else:
        print("The number is positive.")
else:
    print("The number is negative.")

#Age classification

age = int(input("Enter your age: "))

if age >= 0:
    if age < 13:
        print("You are a child.")
    elif age < 20:
        print("You are a teenager.")
    elif age < 60:
        print("You are an adult.")
    else:
        print("You are a senior citizen.")
else:
    print("Invalid age entered.")

#Positive Numbers Count

x = list(map(int,input('Enter Numbers : ').split( ',' )))

positive_count = sum(1 for num in x if num > 0)

print('Positive Numbers Count : ', positive_count)

#Positive Numbers Count

lst = list(map(int,input('Enter Numbers : ').split()))
count = 0

for num in lst:
    if num > 0:
        count += 1

print(count)

#Sum of Numbers Divisible by 3

x = int(input('Enter a Number : '))
sum = 0

for i in range (1,x+1):
    if i % 3 == 0:
        sum += i
    
print(sum)

#Find Words Longer Than 4 Characters

a = list(map(str,input('Enter Words : ').split()))
for char in a:
    if len(char)>4:
        print(char)
'''
