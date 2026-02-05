#FOR LOOP
'''
#1.Sum of First N Natural Numbers

n = int(input())
total = 0
for i in range(1, n + 1):
    total += i
print("Sum:", total)

#2.Print Multiplication Table

num = int(input())
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

#3.Count Vowels in a String

text = input("Enter the text: ")
vowels = "aeiouAEIOU"
count = 0
for char in text:
    if char in vowels:
        count += 1
print("Vowel count:", count)

#4.Print Each Item in a List

fruits = ["apple", "banana", "cherry"]

for fruit in fruits:
    print("I like", fruit)


#5.Check for Prime Number using for loop

num = int(input("Enter a number: "))
is_prime = True
if num <= 1:
    is_prime = False
else:
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            is_prime = False
            break
if is_prime:
    print(f"{num} is a prime number.")
else:
    print(f"{num} is not a prime number.")
'''
#WHILE LOOP
'''
#1.Sum of Digits of a Number
num = int(input())
total = 0
while num > 0:
    digit = num % 10
    total += digit
    num = num // 10
print("Sum of digits:", total)


#2.Reverse a Number

num = int(input())
reverse = 0
while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10
print("Reversed number:", reverse)


#3.Guess the Number Game

secret = int(input("Enter a secret num: "))
guess = -1
while guess != secret:
    guess = int(input("Guess the number (1–10): "))
print("Correct! The number was", secret)
                    (OR)
secret = int(input("Enter a secret num: "))
guess = -1
while guess != secret:
    guess = int(input("Guess the number : "))
    if guess < secret:
        print("Too low! Try again.")
    elif guess > secret:
        print("Too high! Try again.")
print("Correct! The number was", secret)

#4.Counting from 1 to 5

count = 1
while count <= 5:
    print("Count is:", count)
    count += 1

#5.User Input Until Correct Password

password = ""
while password != "open123":
    password = input("Enter the password: ")

print("Access granted.")
'''
lis = list(input("Enter the Input : ").split())

n = len(lis)

i = 0
while i < n:
    print(lis[i])
    i += 1















