#Continue - Skips the remaining steps in current iteration

lst = [1,2,3,4,5,6,7]
for i in lst:
    if i == 5:
        continue
    print(i)

#Remove a String From List
    
str_lst = ['Bob','Charlie','Lilly','Antony']
for char in str_lst:
    if char == 'Lilly':
        continue
    print(char)

str_lst = ['Bob','Charlie','Lilly','Antony']
n = len(str_lst)
i = 1
while i < n+1:
    if str_lst[i-1] == 'Lilly':
        i +=1
        continue
    print(str_lst[i-1])
    i += 1

#Remove the Multiples of a Number
    
n = int(input('Enter last number : '))
m = int(input('Enter the number to remove the multiples : '))
for i in range(1,n+1):
    if i % m == 0:
        continue
    print(i)

#If we give Positive Input it will ask multiple inputs ,
#If we give Negative Input It will Stops and Sum the Previous Inputs

sum = 0
while True:
    num = int(input('Enter a number : '))
    if num < 0:
        break
    sum += num
    
print(sum)
