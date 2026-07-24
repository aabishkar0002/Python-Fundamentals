student = {"Name":"Abishkar","Roll_no":4,"Address":"Kathmandu"}
print(student)
print(type(student))
print(student["Name"])
print(len(student))

#Dict constructor
print(dict(college_name = "Trinity",Postal_code = 22011))

#Accessing Dictionary items

#first way use keys
print(student["Roll_no"]) 

#second way using get method

print(student.get("Roll_no"))

#use keys method to access all items at once Not the values

print(student.keys())

#similarly all values can be accessed using value method

print(student.values())

#items method ->returns as tuples in a list

print(student.items())

#checking if key exists can be done using if else

if "Address" in student:
    print("True")
else:
    print("False")


#changing items___________________________

vehicles = {"brand" : "Lamborghini","Engine": "V12","Type":"Hybrid Ruevelto"}
print(vehicles)
vehicles["brand"] = "Porsche";
print(vehicles)

#or using update method

vehicles.update({"Engine":"V8"})
print(vehicles)

#___________________Adding items_____________

vehicles["year"] = 2026;
print(vehicles)

#alternative

vehicles.update({"color":"Red"})
print(vehicles)

#Removal of items

#using pop

vehicles.pop("brand")#parameters involved
print(vehicles)

#using pop item-> removes the last inserted item

vehicles.popitem()  #No parameters involved
print(vehicles)

del vehicles["Type"];
print(vehicles)

#Loop

for x,y in vehicles.items():
    print(x,y)

#Nested Dictionaries

bachelors5thsem = {"Student1":{"roll_no":4,"name":"Abishkar"},
                   "Student2":{"roll_no":7,"name":"Anish"},
                   "Student3":{"roll_no":21,"name":"Nischaya"}}

print(bachelors5thsem)
print(bachelors5thsem["Student2"]["roll_no"])

#Needs Revision for nested dictionary