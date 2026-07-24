print(12>9) #true
print(9>12) #false
print(12==8) #false
print(12==12)#true
print(12<9) #false
print(9<12) #true

n1 = 4;
n2 = 44;

if(n1>n2):
    print(f"Yes,{n1} is greater than {n2} so ",n1>n2)
else:
    print(f"No,{n2} is greater than {n1} so ",n1>n2)

print(bool(8>9))       #false
print(bool(9>8))       #true
print(bool(0))         #false 0 is false but aside everything 
                       #else is true
#print(bool(01))  #incorrect syntax

print(bool(["apple","Mango","Orange"])) #true
print(bool(["apple","","Orange"])) #true
print(bool([])) #false cause this is literally empty
print(bool([""])) #true cause this is an empty string

print("__________")
def myfunction():
    return True;

print(myfunction());

x  = 3;
print(isinstance(x,str))#false
print(isinstance(x,int))#true


#_______________OPERATORS_________________________________

#1. Arithemetic operators

a = 2
b = 4
c = 2.3

print("\n ....Arithemetic Operators....\n")
print(a+b)  #6
print(a-b)  #-2
print(b-a)  #2
print(a*b)  #8
print(b/a)  #2.0
print(a/b)  #0.5
print(a%b)  #2
print(a**b) #2*2*2*2-> 16 Exponential
print(a//b) #0
print(b//a) #2
print(c//a)#1.0 Floor division lowest near value
print(c/a)#1. something


#__________Assignment Operators____________

print(x:=3)  #Warlus Operator
#same as
x = 3
print(x)

#_______________Ternary operator______________

# age = 16;

# if(age >= 18):
#     print("Eligible to drive");

# else:
#     print("Not Eligible to drive")

#alternative using ternary operator  i.e st1 if condition else st2

age = 16

print("Eligible to drive") if age>=18 else print("Not Eligible to drive")


#______Comparision Operators_______________

#chaining comparision operators is basically boolean


#______Logical Operators_____________ and & or and not

num1 = 3

print(num1>1 and num1>2)    #true
print(not(num1>1 and num1>2))  #false reverse ans
print(num1<4 or num1>10) #true


#______Identity Operators________ is/is not use comapre if they are same object
# in same memory location

p1 = "Mango"
p2 = "Apple"
p3 = p1
print("\n...Identity Operators....\n")
print(p1 is p2) #false
print(p1 is p3)#true particular comparing objects
print(p1 == p3)#true particular comparing values

#_____Membership Operators________in/not in use to test if a sequence
#is present in an object
print("\n..........Membership Operators...............\n")

stationary = ["pen","pencil","Eraser"]

print("pen" in stationary) #true
print("sharpner" in stationary)#false
print("sharpner" not in stationary) #true

print("\n")

station = "columbus";
print("o" in station)#true
print("a" in station)#false
print("o" not in station) #false
print("a" not in station) #true


#_____________operator precedence___________

#()>Exponential>Unary>* > / > // > % > = > - > << > >> > ^ |
#comparision > identity > membership > not > and > or