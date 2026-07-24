fruits = ["apple","mango","orange"]
print(len(fruits));

print(type(fruits))

#list constructor
print("Using constructor...")
print(list(fruits))
print(list((fruits)))
print(list(["apple","Mango"]))
print(list(("apple","banana",11)))

#Accessing items in list

print("\n\nAccessing items in list...\n");

hobby = ["Drawing","Animation","Football"];
print(hobby[2]+hobby[1]+hobby[0])
print(hobby[0]+hobby[-1]+hobby[-2]) #Negative indexing

#accessing range of characters similar to slicing

print(hobby[:1]); #Drawing 
print(hobby[1:3]) #Animation Football
print(hobby[0:-1])#Drawing Animation

#check presence in list

if "Drawing" in hobby:
    print("Drawing is present in list");
else:
    print("Not present")

#Changable changing values;

vehicles = ["car","bike","scooter","train","helicopter","bicycle"]
print("original List of vehicles")
print(vehicles)
print("\n")
print("Changed List...")
vehicles[0] = "Airplane";
vehicles[1:3] = ["skateboard","rocket"]
vehicles[3:6] = ["watermelon"];
print(vehicles)

#Inserting items

subject = ["science","English"]

print("Subject before Insertion..");
print(subject);

print("Subject After Insertion..")
subject.insert(1,"Mathematics")
print(subject);


#Appending items

weather = ["Sunny","Rainy"];
weather.append("Cloudy");
print(weather)

#Extend list

print("\n ..Use of extend")
list1 = [1,2,3,4]
list2 = ["a","b","c","d"]
list3 = ["e","f","g","h"]
list1.extend(list2)
print(list1)
list2.extend(list1)
print(list2)
list2.append(list3)
print(list2)

#Note: extend can work cross between tuple,set,dict,list 

#remove

gender = ["Male","Female","Gay"]
gender.remove("Gay")   #removes via the perticular value/string
print(gender)


animal = ["Monkey","Cheetah","Tiger","Snake"]
animal.pop() #removes last i.e snake
animal.pop(2) #removes particular index
print(animal)


#using del keyword

numbers = [1,2,3,4,5,6,7,8,9,0]
del numbers[2]  #removes number3
print(numbers)
#del numbers #delets entire list
#print(numbers)

#using clear -> clears the entire list

alphabets = ["A","B","C","D","E","F"]
print(alphabets)
alphabets.clear()
print(alphabets)


#Looping Lists

print("\n.........Loops.........")
sample= ["sda","ada","ado"]

for i in sample:
    print(i)

#using len and range

print(len(sample))

for i in range(3):
    print(sample[i])

    #or
for i in range(len(sample)):
    print(sample[i])

#while loop
print("\n using while loop")
vowels = ["a","e","i","o","u"]

j = 0;

while j<len(vowels):
    print(vowels[j])
    j+=1;

#list comprehension

print("List comprehension...")
[print(i) for i in vowels]

#Self question: make list of grocery if items of grocery starts with
#a or b append it to new list use list comprehension
print("big brain time");
grocery = ["tomato","avocado","brinjal","spinach","onion"]
startingaorb = []

# for x in grocery:
#     if "l" in x or "s" in x:
#         startingaorb.append(x)

# print(startingaorb);

[startingaorb.append(x) for x in grocery if "l" in x or "s" in x]
print(startingaorb);

#similarly turn lowercase to uppercase
print("\n___________Qn2___________")

lowerc = ["ant","bug","firefly","housefly"]
upperc = []
[upperc.append(x.upper()) for x in lowerc if x!= x.upper()]
print(upperc)

#Sorting List numerically or alphanumerically

numm = [7,5,23,2,8,1]
numm.sort() #Ascending order
print(numm)
numm.sort(reverse = True) #Descending order
print(numm)
numm.reverse()
print(numm)


#Copy List______________________________________
print("\n__copy method___")

electronics = ["mobile","laptop","computer"];

# technology = electronics  #dont use this as changes in electronics
# print(technology)         #will affect technology

print("first way...use copy method")
technology1 = electronics.copy()
print(technology1)

print("second way...use list method");
technology2 = list(electronics)
print(technology2)

print("third way ..using slice operator");
technology3 = electronics[:]
print(technology3)


#Joining Lists done using append extend and (+) opearator


#list methods every methods so far like .count() .sort() etc