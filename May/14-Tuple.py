#Tuple - Tuple is ordered, immutable collection of elements

tuple_1 = ("Praveen","Python Full Stack","Front End","Aptitude",[14,12,13])

print(tuple_1)
print(tuple_1[2])
print(tuple_1[4])

str_1 = "Praveen"
print(id(str_1))

str_2 = "P r a v e e n"
print(id(str_2))

#Tuple is immutable

'''tuple_1[0] = "Python"
print(tuple_1)

tuple_1[2][0] = 10
print(tuple_1)

tuple_1[2] = [15,13,14]
print(tuple_1)'''

#Operations in Tuple

#Tuple Concatenation

tuple_1 = (1,2,3)
tuple_2 = (4,5,6)
tuple_3 = tuple_1+tuple_2
print(tuple_3)

#Tuple Repetition

tuple_4 = (5,)
new_tuple = tuple_4*10
print(new_tuple)

#Accessing Elements

employee_details = ("Praveen","Student",10,20)
login_time = employee_details[2]
logout_time = employee_details[3]

time_duration = logout_time+login_time
print(time_duration)
print(time_duration*4)

#Slicing

timings = employee_details[2:3]
print(timings)

#Membership Checking

print("Praveen" in employee_details)

#Tuple Unpacking

employee_details = ("Praveen","Student",8,18,10)
name,designation,login,logout,duration = employee_details

print(name)
print(designation)
print(login)
print(logout)
print(duration)

#Builtin Functions

employee_details = ("Praveen","Student",8,18,10)
print(len(employee_details))
print(min((2,5,8)))
print(max((2,5,8)))
print(sum((2,5,8)))

#Example

#(16,4) Second Number is Square Root or not

given_tuple = (16,4)
first = given_tuple[0]
second = given_tuple[1]
square_root = first**0.5

print(square_root == second)
