#Odd or Even Using Modulo
'''
import math

def even_odd(n):

    rem = math.fmod(n,2)

    if rem == 1:
        print("Odd")

    else:
        print("Even")

even_odd(10)
even_odd(11)
'''
#Divide Pizza Equally
'''
import math

r = int(input("Enter the radius : "))
n = int(input("Enter the no.of people : "))

area = math.pi * math.pow(r,2)

person_share = area/n

print(person_share)
'''
#Number of Tiles for a Floor
'''
import math

length = float(input("Enter room length in meters : "))
width = float(input("Enter room width in meters : "))
tile_size = float(input("Enter tile side length in meters : "))

room_area = length * width
tile_area = tile_size ** 2
tiles_needed = math.ceil(room_area / tile_area)

print(f"Total tiles needed: {tiles_needed}")
'''
#Circle Fit Inside a Square
'''
import math

square_side = float(input("Enter the side length of the square : "))
radius = square_side / 2
circle_area = math.pi * radius ** 2

print(f"Radius of the largest circle : {radius}")
print(f"Area of the largest circle : {circle_area:.2f}")
'''
#Find the Diagonal of a Rectangle
'''
import math

length = float(input("Enter rectangle length : "))
width = float(input("Enter rectangle width : "))

diagonal = math.sqrt(math.pow(length, 2) + math.pow(width, 2))
print(f"Diagonal of the rectangle : {diagonal:.2f}")
'''
#Find Height of a Tree Using Angle of Elevation
'''
import math

distance = float(input("Enter distance from tree base (in meters) : "))
angle_deg = float(input("Enter angle of elevation (in degrees) : "))

angle_rad = math.radians(angle_deg)
height = distance * math.tan(angle_rad)

print(f"Estimated height of the tree : {height:.2f} meters")
'''
