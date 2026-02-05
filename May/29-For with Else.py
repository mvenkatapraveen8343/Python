#For With Else

details = {'Name' : 'Praveen',
           'Age' : 21,
           'Place' : 'Hyderabad'
          }

for i,j in details.items():
    print(i,j)

key = input('Enter Key to Search : ')

for i in details:
    if i == key:
        print(details[key])
        break
else:
    print('Key not found')
