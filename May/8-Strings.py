#Strings

str_1 = '1234567890'
str_2 = "1234567890"
multiline_str = '''
                This
                is a
                Python
                Programming
                Language
                '''

print(str_1)
print(str_2)
print(multiline_str)

#Empty String

empty_str = str()

print(empty_str)

num = 10

print(type(num))

num = str(num)
print(type(num))

#Example

str_1 = "It's a Good Day"
str_2 = 'It\'s a Good Day'

print(str_1)
print(str_2)

str_3 = "Hello\nWorld"
print(str_3)

paragraph = "My Name is Mahamkali Venkata Praveen. I am a Python Full Stack Developer.\
I am from Andhra Pradesh."

print(paragraph)

#Operations on Strings

#String concatenation - String Joining

str_1 = "Mahamkali "
str_2 = "Venkata "
str_3 = "Praveen"

new_str = str_1+str_2+str_3

print(new_str)

#String Repetetion - *

str_1 = "PRAVEEN"

print(str_1*10)

#Accessing Elements using Indexing

example = "Mahamkali"

print(example[0])

print(example[-9])

#Slicing - Variable_name[start:stop:step]

sentence = "This is Venkata Praveen"

print(sentence[8:15])

print(sentence[8:])

technology = "Python"

print(technology[::2])

print(technology[::-3])

print(technology[2:0:-2])

#Membership Check - in, not in

print("tho" in technology)

print("tho" not in technology)
