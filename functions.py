def name(name = "anish"): #default parameter values if no arg provided
    print("My name is "+name)

name("Abishkar")
name()

#there can be multiple parameters as well
#similarly can be passed from key = value through call

def color(color1,color2):
    print("Nature is "+ color1+" & "+color2+" in color")

color(color1 = "Red",color2 = "blue")

print("\n")


def student(dictionaries):
    return dictionaries;


data = student({'name':'Abishkar','Roll_no':4,'class':'CSIT'})

print(data)
print(type(data))



#Arbitrary Arguments -> takes any no of arguments use *before argument
# *arg -> accepts any no of positional arguments

def CSIT(*students):
    print(students)

CSIT("Abishkar")
CSIT("Anish","Nischaya")

#Arbitrary Keyword Arguments like how many key value in call willbe passed
# **arg -> acceps any no of keyword args

def employee(**income):

    print("Employee 1.....")
    print(income["name1"]," ",income["salary1"])
    print("Employee 2.....")
    print(income["name2"])

#giving keyword: key = value in call function
employee(name1 = "Himal",salary1 = 20000,name2 ="Anish");


#alterative

def employee(**income):

   print(income)

#giving keyword: key = value in call function
employee(name1 = "Himal",salary1 = 20000);
employee(name2 = "prachanda")

#scopes 
#local scope -> variable inside a function
#global scope-> variable outside a function

#we can declare global scope inside a function using global keyword


def matter():
    global m;
    m = "solid"

matter()
print(m)

#similarly nonlocal keywords works like global but inside the nested 
#funcitons and not outside entirely of the functions

def bless():
    fr = "apple"
    def gless():
        nonlocal fr
        fr = "banana"
    
    gless()

    return fr
res = bless()

print(res)

#note nonlocal only applie for varaible that already had existed before


#python follows LEGB rule where
#L = Local fucntion
#E = Enclosing function (inside to outside)
#G = Global top level
#B = Builtin function
print("\n\tDemonstration of LEGB....")

T = "Global"

def outer():
    T = "Outer"
    def inner():
        T = "Inner"
        print(T)
    inner()
    
    print(T)

outer()

print(T)


#decorated function-> adds extra behaviour to a function

#General syntax of a decorator

def decorator_name(main_functionname):
    def wrapthemainfunction():
        result = print(main_functionname().upper())
        return result;
    return wrapthemainfunction

@decorator_name
def main_function():
    return "This is how a decorator works..."
main_function()


#Metadata-> it can be accesed using __name__ or __doc__
#__name__ -> functions name can be returned

def test1():
    print("Hello")
test1()
print(test1.__name__)


#__doc__ -> it displays strings in comments for more readabilty on testing
#on terminal

def test2():
    """
    So even if this multiline comment may not look gray it is still a comment
    and everything includeing symbols of the comment will be shown in the 
    terminal this is achieved using __doc__ thus metadata refer to this
    """
    print("Yo")
test2()

print(test2.__doc__)

#-------------------------------------------------------

print("\n use of functools.wraps____")

print("\n before functools.wrap...")
def decorator_name(main_functionname):
    def wrapthemainfunction():
        result = print(main_functionname().upper())
        return result;
    return wrapthemainfunction

@decorator_name
def main_function():
    return "This is how a decorator works..."
main_function()
print(main_function.__name__)


print("\n After functools.wrap method.........")

import functools

def decorator_name(main_functionname):
    @functools.wraps(main_functionname)
    def wrapthemainfunction():
        result = print(main_functionname().upper())
        return result;
    return wrapthemainfunction

@decorator_name
def main_function():
    return "This is how a decorator works..."
main_function()
print(main_function.__name__) #will display original name of main function


#___________________lambda functions_________________________

#it is used to create small anonymous function
# syntax lambda arguments:statements

square = lambda b :  b*b

result  = square(5);
print(result)

#for multiple

addition =  lambda i,j,k : i + j + k

print(addition(3,4,5))




def multiply(num1):

    return lambda g : g * num1; num1 = 4

res = multiply(4)

print(res(5)) ##this is like doing g * 4 or 5 *4 5 through same #parameter


#Methods of lambda : map(),filter() and sorted()

#map

print("using map()______")
numbers = (4,5,6,7);
result = tuple(map(lambda x : x + 1,numbers)) #syntax of iterable
print(result)


#filter say numbers less than or equal to 4

print("\n using filter()")
numbe = [1,2,5,0,7,8,3,9,4]
ress = list(filter(lambda x: x<=4,numbe))

print(ress)


sortts = ress
print("sorting it in descending order")
resss = sorted(sortts,reverse = True)
print(resss)

#Recursion

#simple sum of 5 like fibonmacci show the sequence

def fibo(n):

    if n == 0 or n ==1:
        return 1

    else:
        return fibo(n-1)+fibo(n-2)
    

resultt = fibo(8)

for i in range(8):
    print(fibo(i))





