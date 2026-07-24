vehicles = ("car","bike","train");
print(vehicles)


fruits = ("apple",) #for a single tuple , is required
print(fruits)

print(type(fruits))

#checking and accessing tuples is similar to that of a list

#since is not mutable we can convert it to list and convert back into
#tuple

color = ("red","green","blue");

y = list(color) #conversion of tuple into list using list constructor
y[0] = "blue";

#convert back into tuple using tuple constructor
z = tuple(y);

print(z)


#two ways to add items / concatenate

#1. convert into list and append
#2. increment tuple to tuple

ta = ("a","b","c");
tb = ("f",)

ta += tb;
print(ta)

#Again to remove items tuple we either have to conver it to list and work
#or use del key word to delete it all

#unpacking a tuple
emotions = ("sad","angry","depressed")
a,b,c = emotions;
print(a,b,c)

#Use of asterik(*)-> if on unpacking items seems more giving asterk
#will take the remaining elements in list and assinged it to last
#unpack variable eg

stationary =("pen","pencil","eraser","sharpner","scale","box","compass")

(xa,xb,*xc) = stationary

print(xa,xb,xc)


#looping of tuples is similar to that of list

items = ("A","B","C")
print(items.index("A")) #returns the postion of items of tuple

print(items.count("B"))#seaches items nad returns position




