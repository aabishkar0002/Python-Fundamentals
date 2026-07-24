x = min(4,7,3)
print(x)

y = [5,6,7,2]
print(max(y))

#abs absolute number: returns absolute/positive number

z = abs(-45)
print(z)

#pow(x,y)

def expo(a,b):
    return pow(a,b)

result = expo(2,3)
print(result)

#Math module______________________

import math as m

#square

square = m.sqrt(144)
print(square)

#ceiling and floor values

num1 = 2.3

print("...Ceiling value...")
print(m.ceil(num1),f"of {num1}")

print("...Floor value...")
print(m.floor(num1),f"of {num1}")

#pi

print(m.pi)


#_______Self Module Creation___________

import modulegreet as ma

tes = ma.greet("Abishkar")
print(tes)

#Builtin modules in python

#1. platform

import platform as p
os = p.system()
print(os)

#To list all the functions/methods of a module use 
#dir constructor

print(dir(p))

#A module might have multiple methods in order to
#take only one methdo from the module

from modulegreet import person 

print(person["class"])