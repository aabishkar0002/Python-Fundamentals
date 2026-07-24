#range

lower_range = 1
upper_range = 10

interval = range(lower_range,upper_range)
print(interval)
print(list(interval))
print(tuple(interval))

#dict datatype______________________________

student = dict(name = "Abishkar", roll_no = 4)
print(student)

#set datatype : mutable no_duplications unordered_______________

items = set(("pen","pencil","eraser","eraser"))
print(items)

#bool datatype -> true/false__________________________________
age = bool(18)
print(age)

ageis18 = False;

if(ageis18):
    print("Eligible to vote")
else:
    print("Not eligible to vote")


#bytes and bytearray_________________

bii = bytes(7)
print(bii)
print(type(bii))

cii = bytearray(7)
print(cii)
print(type(cii))

#Memoryview -> gives location of  bytes because bytes is required to search

search = memoryview(bytes(4))
print(search)

#complex / typeconversion

n1 = 5;
n2 = 2.5;
n3 = 3 + 5j;

print(complex(n1))
print(int(n2))

# print(int(n3))
# print(float(n3))

#Random Number

import random as r

print("Random Number");
print(r.randrange(1,5))


