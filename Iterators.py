#Iterator : obj that produes nex value in sequence
#contains __iter__() and __next__() method
#Iterable : list,tuples,sets,dictionaries are iterable objs
#it implaments ___iter__() method


fruits = ["Apple","Mango","Banana"]
demo1  = iter(fruits)

"""creates an iterator from an iterable so Python can access its
elements one at a time while keeping track of the current position."""

print(demo1)
print(next(demo1))
print(next(demo1))
print(next(demo1))


veg = {"potato","tomato","spinach"}
ve = iter(veg)

print(ve)
print(veg)

print(next(ve))
print(next(ve))
print(next(ve))

#self iteration crreation

#__iter__() : should always return the iterator
#__next__() : must return next item in sequence allows operation

#making class is compulsory to use these methods

#eg getting decrementing numbers assume first no is 10

class decrementnumber:
    def __iter__(self):
        self.x = 10; #first number as 10
        return self; #return the iterable function itself


    def __next__(self):
        y = self.x;
        self.x -= 1;
        return y
    

decr = decrementnumber();
myiters = iter(decr);
print("\n")
print("Decrementing Numbers from 10...\n")
print("Next item is ", next(myiters))
print("Next item is ", next(myiters))
print("Next item is ", next(myiters))
print("Next item is ", next(myiters))
print("Next item is ", next(myiters))
print("Next item is ", next(myiters))
print("Next item is ", next(myiters))
print("Next item is ", next(myiters))
print("Next item is ", next(myiters))
print("Next item is ", next(myiters))
print("Next item is ", next(myiters))
print("Next item is ", next(myiters))