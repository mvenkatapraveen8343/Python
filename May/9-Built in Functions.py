#Built in Functions

#len()
a = "Praveen"
len(a)

print(len(a))

#min()
b="Salman"
min(b)

print(min(b))

#max()
c="Pavan"
max(c)

print(max(c))

#Sorted
d="Gopi"
sorted(d)

print(sorted(d))

#chr()
a="A"

print(chr(65))

#ord()

#String Methods
str_1="python"

#Case Convertion Methods
upper_string= str_1.upper()

print(upper_string)

lower_string= str_1.lower()

print(lower_string)

capitalize_str = lower_string.capitalize()

print(capitalize_str)

#Testing Methods
a="Praveen Mahamkali"

print(a.endswith("kali"))

print(a.startswith("Prav"))

#Stripping Methods
a=" Praveen "
a1="Praveen Mahamkali"

print(len(a.strip()))

print(len(a1.strip()))

a2="Venkata Praveen"

print(a2.strip())

Special_str="--Praveen--"

print(Special_str.strip("-"))

#Searching Methods
P="Python"

print(P.index("h"))

print(P.index("o"))

print(P.find("i"))

#print(P.index("i"))

#Formating Method
Str_1="This is {}"

print(Str_1.format("Praveen"))

print(Str_1.format("Ajay"))

#Splitting and Joining methods
str_1 ="Praveen and Ajay are friends"

print(str_1.split())

str2="mvenkatapraveen@gmail.com"

print(str2.split("@"))

splitted=str2.split("@")

print("@".join(splitted))
