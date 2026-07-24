# Multi Line String use 3 quotes double or single 

mult_linestring = """ sssssssssssssssssssssssssssssssssssssssssss
sssssssssssss
sssssssssssssssssssssssssssssss
sssssssssss ssssssssssssssssss

sssssssssssssssss"""
print(mult_linestring);


#String is treated as an arrray of characters

word = "Dictionary"
print(word[0])
print(word[2])

#for loop in string

for i in "banana":
    print(i)

#length of a string
print("");
word1 = "Badminton"
print(len(word1))

#Checking characters in a string use 'in' and 'not in'

sentence = "I love animations and drawings teeth"
print("love" in sentence)

if "drawings" in sentence:
    print("Yes, the word 'drawings' is present in the sentence")
else:
    print("Nah string 'drawings' is not present")


print("teeth" not in sentence)

if "teeth" not in sentence:
    print("Yes,The word 'teeth' is not in sentence")
else:
    print("Nope, The word 'teeth' is present in sentence")

#Slicing the Strings______________________________________
slice_word1 = "Hippopotamus"

#Slicing from start
print(slice_word1[:5])

#Slicing from end
print(slice_word1[5:])

#Negative Slicing
print(slice_word1[-3:])
print(slice_word1[-9:-5])
print(slice_word1[1:-7])
print(slice_word1[-7:9])

#Modifying Strings_________________________________

#upper and lower case

word4 = "potato"
word5 = "PIZZA"

print(word4.upper())
print(word5.lower())

#Removing Whitespace -> using strip; occurs at start and end of string

white_string2 = " How old are ya"

print("....Originally....")
print(white_string2)
print("....removal of whitespace infront")
print(white_string2.strip())

#Replacing String_____________________

wword = "Monkey"
print("Originally...")
print(wword)
print("...After Replacement...")

wword = wword.replace("M","J")
wword = wword.replace("k","n")
wword = wword.replace("e","")
print(wword)

ssentence = "Donald Trump is better"
print(ssentence.replace("Trump","Duck"))


#Split String-> splits into sub string; string treated as list with 
#its substring being treated like items in present in the string

sssentence = "Aaditya , is a good boy"
print(sssentence.split())
print(sssentence.split(","))
print(sssentence.split("a"))


#fstrings/formatted strings______________________________
# it lets to insert variables in the string using {}

f_name = "Abishkar"
roll_no = 4
print(f"The student whose roll no is {roll_no} is {f_name}");


new_word = "welcome"
print(new_word[1:3])
