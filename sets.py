color = {"red","blue","yellow"}
print(color)

print(len(color))
print(type(color))

#use of set constructor

print(set(("Apple","Mango","Banana")))

#unlike list and tuple set is unordered so accessing items is done
# thorugh loop
vegetable = {"tomato","garlic","onion","spinach"}
print(vegetable)
#say we have to access garlic



for x in vegetable:
    if(x is "garlic"):
        accessgarlic = x;

print(accessgarlic)
print(set((accessgarlic,))) #therefore , is required  else ot will break ]
#down garlic

print("garlic" in vegetable)#check

#add item

newitem = "potato";
vegetable.add(newitem)
print(vegetable)

#add sets like adding two sets can be done using update method
#This can happen between any iterables meaning that set,dict,and tuples
#as well

La = {1,2,3,4,5,6}
Lb = {"a","b","c","d","e","f"}
La.update(Lb);

print(La)

#To Remove use Remove method or discard method
cloth = {"wool","nylon","synthetic"}
cloth1 = list(cloth);
cloth2 = set(cloth1); #making a copy
print(cloth)
#say remove nylon
cloth.remove("nylon")
print("after...")
print(cloth)

#discarding
print(cloth2)
cloth2.discard("wool");
print(cloth2)

#pop() works as well but this simply removes random item which is 
#clearly not suitable

#clear clears entire set use clear method for it

#similarly del keyword deletes entirety of the set itself

#looping items is same as in list i.e using for loop

#_________________Joining Sets________________________________

#Union -> Joins two or more sets "|" i.e or works the same as well

set1 = {1,2,3,4,5}
set2 = {"a","b","c","d","e"}
set3 = {"A","B","C","D","E"}

#using union
setunion = set1.union(set2,set3)
print(setunion)

#alternative

setor = set1 | set2 |set3
print(setor)

#similarly it can union can happent between other iterals like tuple
#list etc

#alternative i.e using update makes changes to original set

set1.update(set2)
print(set1)

#Intersection->returnsa items that are present in both sets

setA = {"a","b","c","d",1,2}
setB = {1,2,3,4,"d"}

setC = setA.intersection(setB)
print(setC)

#alternative use and &

setD = setA & setB
print(setD)

#alternative using intersection_update: makes changes to original set

setA.intersection_update(setB);
print(setA)

#Difference keeps elements of main set disregarding the common and 
#secondary set

setAA = {"red","blue","green"}
setBB = {"pink", "yellow","purple","blue"}

setCC = setAA.difference(setBB)
print(setCC)

#alternative use - operator

setDD = setAA  - setBB
print(setDD)

#alternative

setAA.difference_update(setBB); #makes changes to primary set
print(setAA)

#Set Difference -> Elements present in sets excluding intersection

setEE = {1,2,3,4}
setFF = {3,4,5,6}

#alternative use xor symbol ^
setHH = setEE ^ setFF
print(setHH)


setGG = setEE.symmetric_difference(setFF)
print(setGG)

#alternative symmetric_difference
#makes changes to primary set

setEE.symmetric_difference_update(setFF)
print(setEE)


#frozen set -> similar to set but now no remove and no add/update
#done using frozenset constructor

fru = frozenset(("Apple","Cherry","Watermelon"))
print(fru)

print(type(fru))