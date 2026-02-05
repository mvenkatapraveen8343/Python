#Logical Operators are and, or, not

'''
and - True, True = True
      True, False = False
      False, True = False
      False, False = False
'''

a = 24
b = 72

print(a>50 and a<100)

'''
or - True, True = True
     True, False = True
     False, True = True
     False, False = False
'''

a = 48

print(a>50 or a<100)

'''
not - True = False
      False = True
'''

print(not a>b)
