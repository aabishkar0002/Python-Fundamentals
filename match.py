#match basically like switch case

day = int(input("Enterd dat 1-7 : "))

match day:

    case 1:
        print("Sunday")
    
    case 2:
        print("Monday")
    
    case 3:
        print("Tueday")
    
    case 4:
        print("Wednesday")
    
    case 5:
        print("Thursday")
    
    case 6:
        print("Friday")
    
    case 7:
        print("Saturday")

    case _:
        print("Error")


# note '_' underscores will always  so to make a default 
# case _ is a wild card that acts like default key word