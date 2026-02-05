'''Syntax
if condition = Block of Code
elif condition = Block of Code
else condition = Block of Code
'''
'''
num = int(input())

if num > 0:
    print('Positive Number')

elif num == 0:
    print('Neither Negative nor Positive')

else:
    print('Negative Number')

color = input()

if color == 'Red':
    print('STOP')

elif color == "Orange":
    print("SLOW DOWN")

elif color == 'Green':
    print("GO")

else:
    print("ERROR!!!")

x = int(input('Enter Your Marks : '))

if x >= 90:
    print("Grade A")

elif x >= 75:
    print('Grade B')

elif x >= 60:
    print('Grade C')

else:
    print('Grade Fail')
'''
bill = int(input("Enter Your Bill : "))

if bill >= 5000:
    discount = (30/100)*bill
    final_price = bill-discount

elif bill >= 3000:
    discount = (20/100)*bill
    final_price = bill-discount

elif bill >= 1000:
    discount = (10/100)*bill
    final_price = bill-discount
   
else:
    final_price = bill

print(f'Your Bill After Discount Applied : {final_price}')
