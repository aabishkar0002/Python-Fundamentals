#2 primitive Loops while loop and for loop
#continue : stops current operation and starts from next operation
#break : completely stops the iteration

#while Loop

i = 0;

while i<6:
    
    i+=1
    if(i == 2):
        continue; #skips 2 and contiues from 3
    elif(i == 5):
        break;   #stops the loop at i=5 so 5 wont print
    print(i)

#result is 0 2 3 4


#For loop break and continue are basically same

#normally 
print("\n testing")
for x in range(2):
    print(x)

print("\n")

for x in range(4,8):  #between 4 to 7 last element isnt counted 8
    print(x)
print("\n")
for x in range(6,15,2):# the third parameter increments each by 3
    print(x)