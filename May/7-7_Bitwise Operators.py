#Bitwise Operators are &, |, ^, ~, >>, <<

a = 3  # 0011 1100
b = 11 # 1011 0100

#Bitwise AND (&)

print(a&b) #0011 (3)

#Bitwise OR (|)

print(a|b) #1011 (11)

#Bitwise XOR (^)

print(a^b) #1000 (8)

#Bitwise NOT (~)

print(~a)  #-(n+1)= -4

print(~b)  #-(n+1)= -12

'''Positive n = -(n+1)
   Negative n = n-1
'''

#Bitwise Left Shift (<<)

a = 7

a<<1

print(a<<1) #a<<n = a*2 power n

#Bitwise Right Shift (>>)

a = 20

a>>1

print(a>>1) #a>>n = a/2 power n
