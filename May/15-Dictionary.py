#Dictionary - A Dictionary is a suitable collection of ordered items that are key value pairs.

dict_1 = {
                  "Name":"Praveen",
                  1:'a',
                  ("Name","ID"):("Praveen","12345678")
                  }
print(dict_1)

'''Characteristics - Mutable
Keys should be Immutable,Unique Key Based Indexing'''

#Creating Dictionary

empty_dict = {}
empty_dict = dict()

alphabets_list = [[1,'a'],[2,'b'],[3,'c'],[4,'d'],[5,'e']]
list_dict = dict(alphabets_list)
print(list_dict)

#Operations on Dictionary

#Key based indexing for accessing elements

person_details = {'Name' : 'Praveen',
                  'ID' : 1357908642,
                  'Mail ID' : 'mvenkatapraveen@gmail.com',
                  'Phone No' : 6301866127
                  }

print(person_details['Mail ID'])

phone_num = person_details['Phone No']

phone_num = str(phone_num)

print(len(phone_num)) == 10

#Get

person_details = {'Name' : 'Praveen',
                  'ID' : 1357908642,
                  'Mail ID' : 'mvenkatapraveen@gmail.com',
                  'Phone No' : 6301866127
                  }

print(person_details.get('Mail ID'))

print(person_details.get('address',-1))

#Adding & Updating a Dictionary

#Adding

person_details = {'Name' : 'Praveen',
                  'ID' : 1357908642,
                  'Mail ID' : 'mvenkatapraveen@gmail.com',
                  'Phone No' : 6301866127
                  }

person_details['Role'] = "Student"

person_details['Mail ID'] = "mvenkatapraveen8343@gmail.com"

print(person_details)

#Update

person_details.update({'Role':'Student','Mail ID':'mahamkalivenkatapraveen@gmail.com'})

print(person_details)

#Remove Key Value Pair

person_details = {'Name' : 'Praveen',
                  'ID' : 1357908642,
                  'Mail ID' : 'mvenkatapraveen@gmail.com',
                  'Phone No' : 6301866127
                  }

#POP - Used to Delete Particular Details

'''person_details.pop('Phone No')

print(person_details)

#POP Item - Used to Delete Last Details

person_details.popitem()

print(person_details)

#Clear - Used to Clear All Data

person_details.clear()

print(person_details)'''

print(person_details.keys())

print(person_details.values())

print(person_details.items())

#Length

length = len(person_details)

print(length)

#Mimimum

minimum = min(person_details)

print(minimum)

#Maximum

maximum = max(person_details)

print(maximum)

student_details = {'Name':'Venkat',
                               'Marks':[98,90,85,60,50,80]
                               }

marks = student_details['Marks']
average_marks = sum(marks)/len(marks)

print(average_marks)

#Find the Average Marks
