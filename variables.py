a = 4
b = 5.0
c = "Abishkar is goated"

print(a,b)
print(c)

#casting / type casting

num = 6
print(float(num))
print(str(num))

# name = "abishkar"
# print(int(name))
# print(float(name))

#Assingning multiple values

first_bencher = "Abishkar"
second_bencher = "Anish"
third_bencher = "Nischaya"

print(first_bencher,second_bencher,third_bencher)


x = 5
y = 7.7
z ="Abishkar";

print(x+y)
#print(x+y+z)
print(x+y,z)

#Use of global keyword

def addition():
   global n1
   n1 = 5
   global n2
   n2 = 6

addition()

print("value of n3 is ",n1+n2)

#data type of the variable___________________________________________

print("datatype of the variable....")

bot1 = 5
bot2 = 4.0
bot3 = "Mountain"

print(type(bot1),type(bot2),type(bot3))

#output + for multi variable string

p1,p2,p3="abishkar","kunwar","chhetri"

print(p1,p2,p3)

#list

gender = ['Male','Female','Binary']
g1 , g2, g3 = gender
print(g1)
print("Data type of g1...",gender,type(gender))
#ex1

print("hello","world")


#ex2

drink = 'tea'

def order():
   global drink;
   drink = 'coffee';

order()

print(drink)


fruits = ("apple","mango","banana");
print(fruits,type(fruits))