import calculator1 as ca
import calculator2 as cb

print("Calculator")

while True:
    print("1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")
    print("5.Square Root")
    print("6.Exponent")

    choice = int(input("Please enter your choice : "))

    if choice == 1:
        a = int(input("Enter first value : "))
        b = int(input("Enter second value : "))
        print(ca.add(a,b))

    elif choice == 2:
        a = int(input("Enter first value : "))
        b = int(input("Enter second value : "))
        print(ca.sub(a,b))

    elif choice == 3:
        a = int(input("Enter first value : "))
        b = int(input("Enter second value : "))
        print(ca.multiply(a,b))

    elif choice == 4:
        a = int(input("Enter first value : "))
        b = int(input("Enter second value : "))
        print(ca.div(a,b))
        
    elif choice == 5:
        a = int(input("Enter a value : "))
        print(cb.sqrt(a))

    elif choice == 6:
        a = int(input("Enter a value : "))
        power = int(input("Enter power value : "))
        print(cb.exp(a,power))

    else:
        break
